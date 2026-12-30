"""Tests for the link checker and the Consistency Guardian. No network is used.

Run from the repository root:
    python3 -m unittest discover -s tests/scripts
"""
import ast
import sys
import unittest
from pathlib import Path
from unittest import mock

SCRIPTS = Path(__file__).resolve().parents[2] / 'scripts'
sys.path.insert(0, str(SCRIPTS))

import consistency_guardian as cg  # noqa: E402
import find_broken_links as fbl  # noqa: E402

ENFORCED = 'The department shall inspect every site. A permit required by this policy may be revoked.\n'


def guardian(provider=None):
    with mock.patch.dict('os.environ', {'LLM_PROVIDER': ''}):
        return cg.ConsistencyGuardian(policies_dir='_policies', llm_provider=provider)


class StressTest(unittest.TestCase):
    def review(self, text, provider=None, answer=None):
        g, review = guardian(provider), cg.PolicyReview('x.md')
        with mock.patch.object(g, 'query_llm', return_value=answer) as query:
            g.adversarial_stress_test(review, text, llm_enabled=bool(provider))
        return review, query

    def test_automatic_expiry_is_flagged(self):
        review, _ = self.review(ENFORCED + 'This section shall expire automatically after five years.')
        self.assertTrue(any('sunset clause' in w for w in review.warnings), review.warnings)

    def test_policy_without_expiry_is_not_flagged(self):
        review, _ = self.review(ENFORCED)
        self.assertFalse(any('sunset clause' in w for w in review.warnings), review.warnings)

    def test_llm_findings_become_warnings(self):
        review, query = self.review(ENFORCED, 'ollama', {'loopholes': ['Owners can split a lot']})
        query.assert_called_once()
        self.assertIn('LLM-detected loopholes: Owners can split a lot', review.warnings)

    def test_llm_is_not_called_unless_enabled(self):
        _, query = self.review(ENFORCED)
        query.assert_not_called()

    def test_no_code_after_a_return(self):
        tree = ast.parse((SCRIPTS / 'consistency_guardian.py').read_text(encoding='utf-8'))
        for node in ast.walk(tree):
            for block in (getattr(node, 'body', None), getattr(node, 'orelse', None)):
                if isinstance(block, list):
                    for statement in block[:-1]:
                        self.assertNotIsInstance(
                            statement, (ast.Return, ast.Raise), f'unreachable code after line {statement.lineno}')


class LinkStatus(unittest.TestCase):
    def test_classify(self):
        page, snapshot = 'https://example.org/a', 'https://web.archive.org/web/2020/https://example.org/a'
        for url, code, expected in [
            (page, 200, 'ok'), (page, 404, 'dead'), (page, 410, 'dead'),
            (page, 202, 'unverified'), (page, 403, 'unverified'), (page, 429, 'unverified'), (page, 503, 'unverified'), (page, None, 'unverified'),
            (snapshot, 404, 'unverified'),
        ]:
            self.assertEqual(fbl.classify(url, code), expected, (url, code))

    def test_get_is_tried_before_a_page_is_called_dead(self):
        head, get = mock.Mock(status_code=404, url='u'), mock.Mock(status_code=200, url='u')
        with mock.patch.object(fbl.SESSION, 'head', return_value=head), \
                mock.patch.object(fbl.SESSION, 'get', return_value=get):
            self.assertEqual(fbl.check_url('https://example.org/a'), (200, 'u'))

    def test_body_links(self):
        body = ('[A](https://example.org/a) and **[B](https://example.org/b):**\n'
                '[C](https://example.org/c_(d)) [local](/policies/)\n'
                'Source: https://example.org/e.\n<https://example.org/f>\n'
                '[again](https://example.org/a)\n')
        self.assertEqual(fbl.body_links(body), [
            (1, 'https://example.org/a'), (1, 'https://example.org/b'), (2, 'https://example.org/c_(d)'),
            (3, 'https://example.org/e'), (4, 'https://example.org/f')])

    def test_guardian_separates_dead_from_blocked(self):
        codes = {'https://example.org/dead': (404, ''), 'https://example.org/blocked': (403, '')}
        sources = {'official_sources': [{'title': 't', 'url': u} for u in codes]}
        review = cg.PolicyReview('x.md')
        with mock.patch.object(cg, 'check_urls', return_value=codes):
            guardian().check_citation_integrity(review, sources)
            guardian().check_inline_examples(review, ' '.join(f'[x]({u})' for u in codes), {})
        self.assertEqual(len([c for c in review.critical if '/dead' in c]), 2, review.critical)
        self.assertFalse([c for c in review.critical if '/blocked' in c], review.critical)
        self.assertEqual(len([w for w in review.warnings if '/blocked' in w]), 2, review.warnings)

    def test_background_reading_is_checked_but_is_not_a_primary_source(self):
        dead = 'https://example.org/dead'
        with mock.patch.object(cg, 'check_urls', return_value={dead: (404, '')}):
            review = cg.PolicyReview('x.md')
            guardian().check_citation_integrity(review, {
                'official_sources': [{'title': 't', 'url': dead}], 'background_reading': [{'title': 't', 'url': dead}]})
            self.assertEqual(len([c for c in review.critical if '/dead' in c]), 2, review.critical)
            self.assertTrue(any('background_reading[0]' in c for c in review.critical), review.critical)
            review = cg.PolicyReview('x.md')
            guardian().check_citation_integrity(review, {'background_reading': [{'title': 't', 'url': dead}]})
            self.assertIn('No official_sources provided', review.critical)

    def test_front_sources_lists_both_fields(self):
        a, b = {'title': 'a', 'url': 'https://example.org/a'}, {'title': 'b', 'url': 'https://example.org/b'}
        self.assertEqual(
            list(fbl.front_sources({'official_sources': [a, 'no link'], 'background_reading': [b]})),
            [('official_sources', 0, a), ('background_reading', 0, b)])
        self.assertEqual(list(fbl.front_sources({'official_sources': None})), [])


if __name__ == '__main__':
    unittest.main()
