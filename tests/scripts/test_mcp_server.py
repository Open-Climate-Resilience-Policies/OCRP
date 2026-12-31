"""Tests for the read-only OCRP MCP server and its API store."""
import asyncio
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'mcp'))
from ocrap_mcp.store import PolicyStore  # noqa: E402

try:
    from ocrap_mcp.server import create_server
except ImportError as exc:  # pragma: no cover - exercised when the MCP SDK is absent
    create_server = None
    MCP_IMPORT_ERROR = exc
else:
    MCP_IMPORT_ERROR = None

FIXTURE = ROOT / 'tests' / 'fixtures' / 'mcp_api'


class StoreTest(unittest.TestCase):
    def setUp(self):
        self.store = PolicyStore(api_dir=FIXTURE)

    def test_search_uses_text_and_taxonomy_filters(self):
        results = self.store.search_policies('cool roofs')
        self.assertEqual(results[0]['slug'], 'urban-heat')
        self.assertIn('cool roofs', results[0]['excerpt'].lower())
        self.assertIn('canonical_url', results[0])
        self.assertEqual(len(self.store.search_policies('solar', sector='energy')), 1)
        self.assertEqual(self.store.search_policies('solar', sector='health'), [])
        self.assertEqual(len(self.store.search_policies('heat', hazard='extreme-heat')), 2)

    def test_policy_records_and_relationships(self):
        policy = self.store.get_policy('urban-heat')
        self.assertEqual(policy['title'], 'Urban Heat Test Policy')
        self.assertIn('content_markdown', policy)
        related = self.store.related_policies('urban-heat')
        self.assertEqual(related['related_policies'][0]['slug'], 'solar-parking')
        self.assertTrue(related['related_policies'][0]['reasons'])
        with self.assertRaises(KeyError):
            self.store.get_policy('does-not-exist')

    def test_taxonomy_and_ideas(self):
        taxonomy = self.store.taxonomy('hazards')
        self.assertEqual(taxonomy['terms']['extreme-heat']['count'], 2)
        ideas = self.store.search_ideas('roofs', status='exploring')
        self.assertEqual(ideas[0]['slug'], 'cool-roof-pilot')
        self.assertEqual(self.store.get_idea('cool-roof-pilot')['status'], 'exploring')

    def test_search_finds_policy_body_text(self):
        results = self.store.search_policies('monitoring')
        self.assertEqual(results[0]['slug'], 'urban-heat')


@unittest.skipIf(create_server is None, f'MCP SDK unavailable: {MCP_IMPORT_ERROR}')
class ServerTest(unittest.TestCase):
    def setUp(self):
        self.server = create_server(PolicyStore(api_dir=FIXTURE))

    def test_tools_are_read_only_and_discoverable(self):
        tools = asyncio.run(self.server.list_tools())
        names = {tool.name for tool in tools}
        self.assertTrue({
            'search_policies', 'get_policy', 'list_policies', 'related_policies',
            'get_taxonomy', 'search_ideas', 'get_idea',
        } <= names)
        self.assertFalse(any('create' in name or 'write' in name or 'update' in name for name in names))

    def test_search_tool_returns_canonical_links(self):
        result = asyncio.run(self.server.call_tool('search_policies', {'query': 'solar', 'limit': 3}))
        serialized = json.dumps(result, default=str)
        self.assertIn('solar-parking', serialized)
        self.assertIn('https://ocrap.net/policies/solar-parking/', serialized)


if __name__ == '__main__':
    unittest.main()
