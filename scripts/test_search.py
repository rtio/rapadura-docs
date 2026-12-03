"""Check the actual MkDocs search artifacts and their language/access boundaries."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class SearchIndexTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temporary = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temporary.cleanup)
        cls.site = Path(temporary.name) / 'site'
        subprocess.run(
            [sys.executable, '-m', 'mkdocs', 'build', '--strict', '--site-dir', str(cls.site)],
            check=True, capture_output=True, text=True,
        )

    def index(self, section, language):
        path = self.site / section / 'search' / f'{language}.json'
        self.assertTrue(path.is_file(), f'MkDocs did not emit the {section or "member"}/{language} search index')
        data = json.loads(path.read_text())
        self.assertEqual(data['schemaVersion'], 1)
        return data['entries']

    def test_member_results_exclude_staff(self):
        entries = self.index('', 'en')
        self.assertTrue(entries)
        self.assertTrue(all(e['url'].startswith('/docs/') for e in entries))
        self.assertFalse(any('/staff/' in e['url'] for e in entries))
        self.assertTrue(any('grant_denied' in e['text'] for e in entries))

    def test_staff_results_stay_in_staff_section(self):
        entries = self.index('staff', 'en')
        self.assertTrue(entries)
        self.assertTrue(all(e['url'].startswith('/docs/staff/') for e in entries))

    def test_portuguese_results_include_labelled_english_references(self):
        entries = self.index('', 'pt')
        self.assertTrue(any(e['url'] == '/docs/pt/comecando.html' and e['language'] == 'pt' for e in entries))
        self.assertTrue(any(e['url'] == '/docs/errors.html' and e['language'] == 'en' for e in entries))
        self.assertFalse(any(e['url'].endswith(('/search.html', '/busca.html')) for e in entries))
        self.assertFalse(any('new MutationObserver' in e['text'] for e in entries))


if __name__ == '__main__':
    unittest.main()
