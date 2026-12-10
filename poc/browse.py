"""Read-only private preview of configured directories."""

import argparse
import os
import re
import stat
from contextlib import contextmanager
from html import escape
from http.cookies import CookieError, SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, quote_from_bytes, unquote_to_bytes, urlsplit

MODES = ('Near', 'Touch', 'Couch')
PROTECTED_NAMES = {'credentials', 'id_rsa', 'id_ed25519', 'authorized_keys', 'shadow'}
PROTECTED_SUFFIXES = {'.key', '.pem', '.p12', '.pfx'}
OPEN_FLAGS = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
STYLE = """
body { font: var(--size)/1.5 "JetBrains Mono", monospace; margin: 1.5rem;
       color: #f5f5f5; background: #141414; }
h1 { font-size: 1.2em; overflow-wrap: anywhere; }
a { color: #a9d9ff; overflow-wrap: anywhere; }
nav { display: flex; gap: .75rem; flex-wrap: wrap; margin-bottom: 1em; }
nav a { min-height: var(--target); display: inline-flex; align-items: center; }
ul { margin: 0; padding: 0; list-style: none; }
li a { display: inline-flex; align-items: center; min-height: var(--target); }
"""


def allowed(name):
    lower = name.lower()
    return (bool(name) and not name.startswith('.') and not {'\x00', '/', '\\'}.intersection(name)
            and lower not in PROTECTED_NAMES and Path(lower).suffix not in PROTECTED_SUFFIXES)


def href(parts):
    return '/' + '/'.join(quote_from_bytes(os.fsencode(part), safe='') for part in parts)


def visible(name):
    return ''.join(char if char.isprintable() else f'\\u{ord(char):04x}' for char in name)


@contextmanager
def open_entry(root, parts):
    directory = os.open(root, OPEN_FLAGS | os.O_DIRECTORY)
    try:
        for index, part in enumerate(parts):
            flags = OPEN_FLAGS | (os.O_DIRECTORY if index < len(parts) - 1 else 0)
            child = os.open(part, flags, dir_fd=directory)
            os.close(directory)
            directory = child
        yield directory
    finally:
        os.close(directory)


def entries(directory):
    with os.scandir(directory) as scan:
        return sorted(
            (item.name, item.is_dir(follow_symlinks=False))
            for item in scan
            if allowed(item.name) and (item.is_dir(follow_symlinks=False) or item.is_file(follow_symlinks=False))
        )


def page(parts, children, mode, with_font):
    sizes = {'Near': (16, 24), 'Touch': (19, 44), 'Couch': (28, 56)}
    size, target = sizes[mode]
    location = href(parts)
    title = escape(visible('/' + '/'.join(parts)))
    modes = []
    for option in MODES:
        current = ' aria-current="true"' if option == mode else ''
        modes.append(f'<a href="{location}?mode={option}"{current}>{option}</a>')
    parent = f'<li><a href="{href(parts[:-1])}">../</a></li>' if parts else ''
    links = []
    for name, is_directory in children:
        label = escape(visible(name)) + ('/' if is_directory else '')
        links.append(f'<li><a href="{href([*parts, name])}">{label}</a></li>')
    font = "@font-face { font-family: 'JetBrains Mono'; src: url('/.font'); }" if with_font else ''
    return f"""<!doctype html>
<html lang="en">
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Umbrella</title>
<style>:root {{ --size: {size}px; --target: {target}px; }}{font}{STYLE}</style>
<main><h1>{title}</h1><nav aria-label="Display mode">{''.join(modes)}</nav>
<ul>{parent}{''.join(links)}</ul></main></html>"""


class FileServer(ThreadingHTTPServer):
    def __init__(self, address, roots, font=None):
        self.roots = roots
        self.font = font
        self.font_type = 'font/woff2' if font and font.startswith(b'wOF2') else 'font/ttf'
        super().__init__(address, FileHandler)


class FileHandler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def selected_mode(self, query):
        requested = parse_qs(query).get('mode', [''])[0]
        if requested in MODES:
            return requested, requested
        try:
            preference = SimpleCookie(self.headers.get('Cookie', '')).get('umbrella_mode')
        except CookieError:
            preference = None
        if preference and preference.value in MODES:
            return preference.value, None
        return 'Near', None

    def start_response(self, status, content_type, length, **headers):
        self.send_response(status)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(length))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Content-Security-Policy',
                         "default-src 'none'; font-src 'self'; style-src 'unsafe-inline'; frame-ancestors 'none'")
        for key, value in headers.items():
            self.send_header(key.replace('_', '-'), value)
        self.end_headers()

    def reply(self, status, message, content_type='text/plain; charset=utf-8', **headers):
        data = message.encode('utf-8')
        self.start_response(status, content_type, len(data), **headers)
        if self.command != 'HEAD':
            self.wfile.write(data)

    def do_HEAD(self):
        self.do_GET()

    def do_GET(self):
        try:
            route = urlsplit(self.path)
            if route.path == '/.font' and self.server.font:
                self.start_response(200, self.server.font_type, len(self.server.font))
                if self.command != 'HEAD':
                    self.wfile.write(self.server.font)
                return
            parts = [os.fsdecode(unquote_to_bytes(part)) for part in route.path.split('/')[1:] if part]
            if not all(map(allowed, parts)) or (parts and parts[0] not in self.server.roots):
                self.reply(404, 'File or folder not found.')
                return
            mode, cookie = self.selected_mode(route.query)
            if not parts:
                self.directory(parts, [(alias, True) for alias in sorted(self.server.roots)], mode, cookie)
                return
            with open_entry(self.server.roots[parts[0]], parts[1:]) as descriptor:
                metadata = os.fstat(descriptor)
                if stat.S_ISDIR(metadata.st_mode):
                    self.directory(parts, entries(descriptor), mode, cookie)
                elif stat.S_ISREG(metadata.st_mode):
                    name = quote_from_bytes(os.fsencode(parts[-1]), safe='')
                    self.start_response(200, 'application/octet-stream', metadata.st_size,
                                        Content_Disposition=f"attachment; filename*=UTF-8''{name}")
                    if self.command != 'HEAD':
                        with os.fdopen(os.dup(descriptor), 'rb') as data:
                            remaining = metadata.st_size
                            while remaining and (chunk := data.read(min(remaining, 65536))):
                                self.wfile.write(chunk)
                                remaining -= len(chunk)
                else:
                    self.reply(404, 'File or folder not found.')
        except (BrokenPipeError, ConnectionResetError):
            return
        except PermissionError:
            self.reply(403, 'This folder or file is inaccessible.')
        except (OSError, ValueError):
            self.reply(404, 'File or folder not found.')

    def directory(self, parts, children, mode, cookie):
        headers = {}
        if cookie:
            headers['Set_Cookie'] = f'umbrella_mode={cookie}; Path=/; Max-Age=31536000; SameSite=Lax; HttpOnly'
        self.reply(200, page(parts, children, mode, bool(self.server.font)),
                   'text/html; charset=utf-8', **headers)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', action='append', metavar='NAME=PATH', required=True)
    parser.add_argument('--port', type=int, default=8771)
    parser.add_argument('--font', type=Path, help='Optional local JetBrains Mono TTF or WOFF2 file')
    args = parser.parse_args()
    roots = {}
    for mapping in args.root:
        name, _, value = mapping.partition('=')
        path = Path(value).expanduser().resolve()
        if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,63}', name) or not allowed(name) or name in roots or not value:
            parser.error('Provide distinct root names in NAME=PATH form.')
        if not path.is_dir() or path == path.parent:
            parser.error('Each root must be a selected directory beneath the filesystem root.')
        roots[name] = path
    font = args.font.read_bytes() if args.font else None
    if font is not None and not font.startswith((b'wOF2', b'\x00\x01\x00\x00')):
        parser.error('Expected a TrueType or WOFF2 font.')
    with FileServer(('127.0.0.1', args.port), roots, font) as server:
        print(f'Umbrella file preview at http://127.0.0.1:{server.server_port}/', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == '__main__':
    main()
