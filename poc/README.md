# Local discovery experiment

This independently testable experiment demonstrates that an external application can declare capabilities without modifying Umbrella. It does not implement identity, authorization, data sharing, plugin execution, persistence, or synchronization.

Tested with Python 3.11.2; uses only the standard library. From the repository root:

```sh
python3 poc/discover.py examples
python3 -m unittest discover -s poc/tests -v
```

Point the command at any directory containing third-party declarations, including one outside this repository. It recursively reads `umbrella-module.json` files and prints a deterministic JSON list. No registration in Umbrella source is necessary. The tests create applications in temporary directories to demonstrate this boundary.

A successful scan exits 0, including an empty scan. Invalid input exits 1 and writes an error to stderr without partial JSON on stdout. Symbolic links are excluded. Discovery reads metadata only; selecting a scan root is not a security sandbox against concurrent hostile filesystem changes. Scan directories you control. The manifest protocol is experimental; see the module specification for its rules and limitations.

## Read-only file browser

Start with a curated sample directory. The preview binds to loopback and
accepts one or more named roots. It lists plain filenames and directories,
downloads files as attachments, and remembers the selected Near, Touch, or
Couch mode per browser. Use `--font` with a local JetBrains Mono TTF or WOFF2 file
to serve that font alongside the preview.

```sh
python3 poc/browse.py --root Samples=/path/to/sample-files
```

Open `http://127.0.0.1:8771/`. Use the private HTTPS deployment for remote
devices after selecting the intended roots. Keep credentials and private
files outside those roots. The preview excludes hidden entries, symlinks,
and common key files.
