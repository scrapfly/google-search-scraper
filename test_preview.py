import ast
import unittest

from preview import Example


class TestExample(unittest.TestCase):
    def test_runner_contract(self):
        self.assertEqual(Example.describe(), {'scrape_serp': ['query', 'max_pages', 'resolve_goto_urls'], 'scrape_keywords': ['query'], 'find_google_map_places': ['query'], 'scrape_google_map_places': ['urls'], 'scrape_ai_mode': ['query', 'hl', 'gl']})

    def test_missing_parameter(self):
        args = ast.parse("def fetch(url, *, language): pass").body[0].args
        call = ast.parse("fetch('sample')").body[0].value
        with self.assertRaises(TypeError):
            Example.bind(args, call)
