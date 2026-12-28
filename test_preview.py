import ast
import unittest

from preview import Example


class TestExample(unittest.TestCase):
    def test_runner_contract(self):
        self.assertEqual(Example.describe(), {'scrape_serp': {'async': True, 'parameters': ['query', 'max_pages', 'resolve_goto_urls']}, 'scrape_keywords': {'async': True, 'parameters': ['query']}, 'find_google_map_places': {'async': True, 'parameters': ['query']}, 'scrape_google_map_places': {'async': True, 'parameters': ['urls']}, 'scrape_ai_mode': {'async': True, 'parameters': ['query', 'hl', 'gl']}})

    def test_missing_parameter(self):
        args = ast.parse("def fetch(url, *, language): pass").body[0].args
        call = ast.parse("fetch('sample')").body[0].value
        with self.assertRaises(TypeError):
            Example.bind(args, call)
    def test_async_contract(self):
        regular = ast.parse("def fetch(url): pass").body[0]
        coroutine = ast.parse("async def fetch(url): pass").body[0]
        self.assertNotEqual(Example.signature(regular), Example.signature(coroutine))
