import os
import tempfile
import unittest
from pathlib import Path

import artifact as publisher

BASE = Path(__file__).resolve().parents[1]
SECRET = b'synthetic-test-value'

def write(path, data=b'public'):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


class ArtifactTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        self.root = Path(temp.name); self.source = self.root / 'source'
        for name in publisher.REQUIRED:
            write(self.source / name)

    def test_image_context_preserves_bytes_and_has_content_identity(self):
        write(self.source / 'recipes/v1/prompt.mjs', bytes([0, 255, 32]))
        first = publisher.prepare(self.source, self.root / 'first')
        second = publisher.prepare(self.source, self.root / 'second')
        self.assertEqual(first, second)
        self.assertEqual((self.root / 'first/public/recipes/v1/prompt.mjs').read_bytes(), bytes([0, 255, 32]))
        self.assertEqual((self.root / 'first/Dockerfile').read_bytes(), (BASE / 'image/Dockerfile').read_bytes())
        write(self.source / 'index.html', b'new release')
        self.assertNotEqual(first['tag'], publisher.prepare(self.source, self.root / 'third')['tag'])

    def test_prepare_sets_world_readable_modes_under_strict_umask(self):
        write(self.source / 'recipes/v1/prompt.mjs', b'export default 1;\n')
        old_umask = os.umask(0o077)
        try:
            ctx = self.root / 'strict'
            publisher.prepare(self.source, ctx)
        finally:
            os.umask(old_umask)
        for rel in ['Dockerfile', 'nginx.conf', 'public/index.html', 'public/en/index.html', 'public/recipes/v1/prompt.mjs']:
            self.assertEqual((ctx / rel).stat().st_mode & 0o777, 0o644, rel)
        for rel in ['public', 'public/en', 'public/recipes', 'public/recipes/v1']:
            self.assertEqual((ctx / rel).stat().st_mode & 0o777, 0o755, rel)

    def test_unsafe_and_incomplete_artifacts_make_no_context(self):
        for kind in ['missing', 'hidden', 'symlink', 'fifo', 'large', 'extension', 'control', 'backslash']:
            with self.subTest(kind=kind), tempfile.TemporaryDirectory() as directory:
                root = Path(directory); source = root / 'public'
                for name in publisher.REQUIRED: write(source / name)
                if kind == 'missing': (source / 'index.html').unlink()
                if kind == 'hidden': write(source / '.env', SECRET)
                if kind == 'symlink': (source / 'link.html').symlink_to(source / 'index.html')
                if kind == 'fifo': os.mkfifo(source / 'pipe.html')
                if kind == 'large': write(source / 'large.png', b'x' * (10 * 1024 ** 2 + 1))
                if kind == 'extension': write(source / 'server.php', SECRET)
                if kind == 'control': write(source / 'bad\n.html')
                if kind == 'backslash': write(source / 'bad\\name.html')
                with self.assertRaises(ValueError) as error: publisher.prepare(source, root / 'context')
                self.assertNotIn(SECRET.decode(), str(error.exception))
                self.assertFalse((root / 'context').exists())

    def test_refuses_source_symlink_existing_or_overlapping_context(self):
        linked = self.root / 'linked'; linked.symlink_to(self.source, target_is_directory=True)
        for source, destination in [(linked, self.root / 'context'), (self.source, self.source),
                                    (self.source, self.source / 'nested'), (self.source, self.root)]:
            with self.assertRaises(ValueError): publisher.prepare(source, destination)

    def test_rejects_missing_media_on_nested_pages(self):
        for number, media in enumerate(['<video><source src="../media/missing.mp4"></video>',
                      '<video><track src="../media/missing.vtt"></video>',
                      '<video poster="../media/missing.jpg"></video>']):
            with self.subTest(media=media):
                write(self.source / 'en/index.html', media.encode())
                destination = self.root / f'missing-media-{number}'
                with self.assertRaises(ValueError):
                    publisher.prepare(self.source, destination)
                self.assertFalse(destination.exists())

    def test_accepts_relative_media_on_nested_pages(self):
        write(self.source / 'media/poster.jpg', b'public-image')
        write(self.source / 'en/index.html', b'<img src="../media/poster.jpg" alt="Example">')
        destination = self.root / 'relative-media'
        publisher.prepare(self.source, destination)
        self.assertEqual((destination / 'public/media/poster.jpg').read_bytes(), b'public-image')

    def test_prepare_preserves_nonzero_mtimes_and_checks_index_assets(self):
        write(self.source / 'assets/docs-AAA111.css', b'body{}')
        write(self.source / 'assets/docs-AAA111.woff2', b'font')
        write(self.source / 'assets/docs-AAA111.js', b'console.log(1);')
        write(
            self.source / 'index.html',
            (
                '<link rel="preload" href="assets/docs-AAA111.woff2" as="font">'
                '<link rel="stylesheet" href="assets/docs-AAA111.css">'
                '<script type="module" src="assets/docs-AAA111.js"></script>'
                '<script src="https://example.invalid/external.js"></script>'
            ).encode(),
        )
        ctx = self.root / 'checked'
        publisher.prepare(self.source, ctx)
        self.assertGreater((ctx / 'public/index.html').stat().st_mtime, 0)

        for bad_html in [
            b'<link rel="stylesheet" href="assets/docs-MISSING.css">',
            b'<script type="module" src="/docs/assets/docs-MISSING.js"></script>',
            b'<link rel="stylesheet" href="../outside.css">',
        ]:
            with self.subTest(bad_html=bad_html), tempfile.TemporaryDirectory() as directory:
                src = Path(directory) / 'src'
                for name in publisher.REQUIRED:
                    write(src / name)
                write(src / 'index.html', bad_html)
                with self.assertRaises(ValueError):
                    publisher.prepare(src, Path(directory) / 'out')
                self.assertFalse((Path(directory) / 'out').exists())


if __name__ == "__main__":
    unittest.main()
