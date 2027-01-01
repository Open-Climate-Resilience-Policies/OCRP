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

    def test_media_requires_explicit_alt_and_rejects_placeholders(self):
        taxonomy = bk.load_taxonomy(ROOT / 'data' / 'taxonomy.yaml')

        def load_with_media(media):
            with tempfile.TemporaryDirectory() as tmp:
                policy_dir = Path(tmp)
                frontmatter = {
                    'layout': 'policy', 'title': 'Test policy', 'slug': 'test-policy',
                    'date': '2026-12-31', 'keywords': ['test', 'example'],
                    'summary': 'A test policy', 'official_sources': [],
                    'related_policies': [],
                    'taxonomy': {
                        'sectors': ['buildings'], 'hazards': ['extreme-heat'],
                        'levels': ['municipal'], 'instruments': ['mandate-standard'],
                        'impacts': ['health'],
                    },
                    'media': media,
                }
                (policy_dir / 'test-policy.md').write_text(
                    '---\n' + yaml.safe_dump(frontmatter, sort_keys=False) + '---\nBody\n', encoding='utf-8'
                )
                return bk.load_policies(taxonomy, policy_dir, strict=False)

        policies, errors = load_with_media([{
            'url': '/assets/images/heat-map.png',
            'alt': 'Map showing neighborhoods with the highest urban heat exposure',
            'caption': 'Urban heat exposure by neighborhood',
            'description': 'Dark areas mark the hottest neighborhoods; values are annual averages.',
            'width': 1200, 'height': 630,
        }])
        self.assertEqual(errors, [])
        self.assertEqual(len(policies['test-policy']['media']), 1)

        policies, errors = load_with_media([{'url': '/assets/images/divider.png', 'alt': ''}])
        self.assertEqual(errors, [])

        for media, expected in [
            ([{'url': '/assets/images/heat-map.png'}], 'alt is required'),
            ([{'url': '/assets/images/heat-map.png', 'alt': 'image'}], 'placeholder'),
            ([{'url': '/assets/images/heat-map.png', 'alt': 'heat-map.png'}], 'must not repeat the filename'),
            ([{'url': '/assets/images/heat-map.png', 'alt': 'A map', 'width': 0}], 'positive integer'),
            ([{'url': '/assets/images/heat-map.png', 'alt': 'A map', 'caption': 42}], 'caption must be a string'),
            ('not-a-list', 'media must be a list'),
        ]:
            _, errors = load_with_media(media)
            self.assertTrue(any(expected in error for error in errors), (media, errors))

    def test_equity_cost_metadata_is_validated(self):
        taxonomy = bk.load_taxonomy(ROOT / 'data' / 'taxonomy.yaml')

        def load_with_fields(extra):
            with tempfile.TemporaryDirectory() as tmp:
                policy_dir = Path(tmp)
                frontmatter = {
                    'layout': 'policy', 'title': 'Test policy', 'slug': 'test-policy',
                    'date': '2026-12-31', 'keywords': ['test', 'example'],
                    'summary': 'A test policy', 'official_sources': [],
                    'related_policies': [],
                    'taxonomy': {
                        'sectors': ['buildings'], 'hazards': ['extreme-heat'],
                        'levels': ['municipal'], 'instruments': ['mandate-standard'],
                        'impacts': ['affordability', 'equity'],
                    },
                }
                frontmatter.update(extra)
                (policy_dir / 'test-policy.md').write_text(
                    '---\n' + yaml.safe_dump(frontmatter, sort_keys=False) + '---\nBody\n', encoding='utf-8'
                )
                return bk.load_policies(taxonomy, policy_dir, strict=False)

        policies, errors = load_with_fields({
            'equity_mechanism': ['Tenant right to install cooling equipment'],
            'cost_considerations': ['Permit fees are waived for low-income households'],
            'fiscal_profile': {'cost_range': 'medium', 'cost_type': 'public investment'},
        })
        self.assertEqual(errors, [])
        self.assertEqual(len(policies['test-policy']['equity_mechanism']), 1)
        self.assertEqual(policies['test-policy']['fiscal_profile']['cost_range'], 'medium')

        for extra, expected in [
            ({'equity_mechanism': 'not-a-list'}, 'equity_mechanism must be a list'),
            ({'cost_considerations': [42]}, 'cost_considerations[0] must be a non-empty string'),
            ({'fiscal_profile': 'not-an-object'}, 'fiscal_profile must be an object'),
            ({'fiscal_profile': {'cost_range': 42}}, 'fiscal_profile.cost_range must be a string'),
        ]:
            _, errors = load_with_fields(extra)
            self.assertTrue(any(expected in error for error in errors), (extra, errors))


if __name__ == '__main__':
    unittest.main()
