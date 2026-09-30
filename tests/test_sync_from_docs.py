import contextlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch


SPEC = importlib.util.spec_from_file_location(
    'wiki_sync', Path(__file__).resolve().parents[1] / 'sync_from_docs.py')
sync = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(sync)


class WikiSyncTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        base = Path(self.temp.name)
        self.docs = base / 'docs'
        self.wiki = base / 'wiki'
        self.wiki.mkdir()
        (self.docs / '.vitepress').mkdir(parents=True)
        self.sidebar = [{
            'key': 'section', 'text': 'New section', 'items': [{
                'key': 'group', 'text': 'Nested group', 'items': [{
                    'key': 'page', 'text': 'New page', 'link': '/new-section/Page',
                }],
            }],
        }]
        (self.docs / '.vitepress/sidebar.json').write_text(json.dumps(self.sidebar))
        for root in (self.docs, self.docs / 'translations/ru'):
            (root / 'new-section').mkdir(parents=True)
            (root / 'new-section/Page.md').write_text('# Title\n\n## Section\n')
            (root / 'index.md').write_text('---\nname: MiniOS\ntext: Docs\n---\n')
        for name, value in {
                'DOCS_DIR': self.docs, 'WIKI_DIR': self.wiki,
                'TRANSLATIONS_DIR': self.docs / 'translations',
                'I18N_DIR': self.docs / '.vitepress/i18n',
                'SOURCE_MESSAGES': {}}.items():
            mock = patch.object(sync, name, value)
            mock.start()
            self.addCleanup(mock.stop)

    def run_sync(self, *args):
        with patch('sys.argv', ['sync_from_docs.py'] + list(args)), \
                contextlib.redirect_stdout(io.StringIO()):
            return sync.main()

    def test_new_sections_and_nested_navigation_sync_in_both_languages(self):
        self.assertEqual(self.run_sync('--check'), 1)
        self.assertEqual(list(self.wiki.iterdir()), [])
        self.assertEqual(self.run_sync(), 0)
        self.assertTrue((self.wiki / 'Page.md').is_file())
        self.assertTrue((self.wiki / 'Page-ru.md').is_file())
        self.assertIn('(Page-ru)', (self.wiki / 'Home-ru.md').read_text())
        before = {p.name: p.read_bytes() for p in self.wiki.iterdir()}
        self.assertEqual(self.run_sync('--check'), 0)
        self.assertEqual(self.run_sync(), 0)
        self.assertEqual(before, {p.name: p.read_bytes() for p in self.wiki.iterdir()})

    def test_missing_translation_fails_before_writing_any_pages(self):
        (self.docs / 'translations/ru/new-section/Page.md').unlink()
        with self.assertRaisesRegex(ValueError, 'Navigation page is missing'):
            self.run_sync()
        self.assertEqual(list(self.wiki.iterdir()), [])

    def test_flat_page_collision_is_not_silently_overwritten(self):
        (self.docs / 'new-section/nested').mkdir()
        (self.docs / 'new-section/nested/Page.md').write_text('# Duplicate\n')
        with self.assertRaisesRegex(ValueError, 'Wiki page name collision'):
            self.run_sync()
        self.assertEqual(list(self.wiki.iterdir()), [])

    def test_localized_anchors_do_not_change_fenced_code(self):
        source = '# Title\n```sh\n# Comment\n```\n## Next\n'
        translated = '# Заголовок\n```sh\n# Комментарий\n```\n## Далее\n'
        result = sync.add_source_heading_anchors(translated, source)
        self.assertIn('```sh\n# Комментарий\n```', result)
        self.assertIn('<a id="next"></a>\n## Далее', result)
        self.assertNotIn('id="comment"', result)


if __name__ == '__main__':
    unittest.main()
