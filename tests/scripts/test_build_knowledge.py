"""Tests for the generated policy knowledge layer and its JSON Schemas."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

import jsonschema
import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
import build_knowledge as bk  # noqa: E402


class KnowledgeBuildTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.summary = bk.build(ROOT)
        cls.api = ROOT / 'api' / 'v1'
        cls.schema_dir = ROOT / 'data' / 'schema' / 'v1'

    def load(self, name):
        return json.loads((self.api / name).read_text(encoding='utf-8'))

    def schema(self, name):
        return json.loads((self.schema_dir / name).read_text(encoding='utf-8'))

    def test_outputs_exist_and_counts_match(self):
        self.assertEqual(self.summary['policy_count'], 32)
        self.assertGreaterEqual(self.summary['idea_count'], 1)
        self.assertGreater(self.summary['topic_pages'], 32)
        index = self.load('policies.json')
        self.assertEqual(index['count'], 32)
        self.assertEqual(len(index['policies']), 32)
        self.assertTrue((ROOT / 'topics' / 'index.md').exists())
        self.assertTrue((ROOT / 'topics' / 'hazards' / 'extreme-heat.md').exists())

    def test_api_files_validate_against_schemas(self):
        pairs = [
            ('policies.json', 'policies-index.json'),
            ('taxonomy.json', 'taxonomy.json'),
            ('graph.json', 'graph.json'),
            ('ideas.json', 'ideas.json'),
        ]
        for instance_name, schema_name in pairs:
            jsonschema.validate(self.load(instance_name), self.schema(schema_name))
        policy_schema = self.schema('policy.json')
        for record_path in sorted((self.api / 'policies').glob('*.json')):
            jsonschema.validate(json.loads(record_path.read_text(encoding='utf-8')), policy_schema)

    def test_graph_links_policies_to_terms_sources_and_each_other(self):
        graph = self.load('graph.json')
        nodes = {node['id'] for node in graph['nodes']}
        edge_types = {edge['type'] for edge in graph['edges']}
        self.assertTrue({'policy:urban-heat-model', 'term:hazards:extreme-heat'} <= nodes)
        self.assertTrue({'tagged_with', 'cites', 'related_to'} <= edge_types)
        self.assertTrue(any(node['type'] == 'source' for node in graph['nodes']))

    def test_taxonomy_migration_is_complete(self):
        taxonomy = bk.load_taxonomy(ROOT / 'data' / 'taxonomy.yaml')
        policies, errors = bk.load_policies(taxonomy, ROOT / '_policies', strict=False)
        self.assertEqual(errors, [])
        for slug, policy in policies.items():
            for facet in bk.FACETS:
                self.assertTrue(policy['taxonomy'][facet], f'{slug} has no {facet} terms')
        terms = bk.build_terms(taxonomy, policies)
        self.assertEqual(terms['hazards']['extreme-heat']['count'], 9)

    def test_unknown_related_policy_is_rejected(self):
        taxonomy = bk.load_taxonomy(ROOT / 'data' / 'taxonomy.yaml')
        with tempfile.TemporaryDirectory() as tmp:
            policy_dir = Path(tmp)
            frontmatter = {
                'layout': 'policy', 'title': 'Test policy', 'slug': 'test-policy',
                'date': '2026-12-31', 'keywords': ['test', 'example'],
                'summary': 'A test policy', 'official_sources': [],
                'related_policies': ['does-not-exist'],
                'taxonomy': {
                    'sectors': ['buildings'], 'hazards': ['extreme-heat'],
                    'levels': ['municipal'], 'instruments': ['mandate-standard'],
                    'impacts': ['health'],
                },
            }
            (policy_dir / 'test-policy.md').write_text(
                '---\n' + yaml.safe_dump(frontmatter, sort_keys=False) + '---\nBody\n', encoding='utf-8'
            )
            with self.assertRaises(ValueError):
                bk.load_policies(taxonomy, policy_dir, strict=True)


if __name__ == '__main__':
    unittest.main()
