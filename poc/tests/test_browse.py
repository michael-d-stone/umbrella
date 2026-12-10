import os
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from browse import allowed, entries, href, open_entry, page


class BrowserPreviewTest(unittest.TestCase):
    def test_names_and_symlinks_stay_inside_the_selected_root(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            root = base / 'selected'
            root.mkdir()
            (root / 'visible & ready').write_bytes(b'available')
            (root / 'folder').mkdir()
            (root / 'credentials').write_bytes(b'private')
            (root / '.git').mkdir()
            (root / 'private.key').write_bytes(b'private')
            (base / 'outside').write_bytes(b'outside')
            (root / 'loose-link').symlink_to(base / 'outside')
            (root / 'dir-link').symlink_to(base, target_is_directory=True)
            with open_entry(root, []) as descriptor:
                self.assertEqual(entries(descriptor), [('folder', True), ('visible & ready', False)])
            with open_entry(root, ['visible & ready']) as descriptor:
                self.assertEqual(os.read(descriptor, 50), b'available')
            for path in (['loose-link'], ['dir-link', 'outside']):
                with self.assertRaises(OSError), open_entry(root, path):
                    self.fail('Following a symlink would leave the selected root.')
            self.assertTrue(all(not allowed(part) for part in ('..', '.', 'a/b', 'a\\b', 'x\x00y')))

    def test_path_escaping_and_mode_are_consistent(self):
        self.assertEqual(href(['Samples', 'visible & ready']), '/Samples/visible%20%26%20ready')
        listing = page(['Samples'], [('visible <tag>', False)], 'Touch', False)
        self.assertIn('visible &lt;tag&gt;', listing)
        self.assertIn('href="/">../</a>', listing)
        self.assertIn('mode=Touch" aria-current="true"', listing)
