"""Data access and search for the OCRP knowledge API (read-only).

The API can be loaded from a local directory (offline, after running
`python scripts/build_knowledge.py`) or from the public ocrap.net API.
No tool arguments control the source URL, which keeps the server from becoming
an arbitrary URL fetcher.
"""
from __future__ import annotations

from collections import Counter
import json
import os
from pathlib import Path
import re
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin
from urllib.request import Request, urlopen

DEFAULT_API_URL = 'https://ocrap.net/api/v1/'


class DataSourceError(RuntimeError):
    """Raised when the knowledge API cannot be read."""


class PolicyStore:
    def __init__(self, api_dir: str | Path | None = None, api_url: str | None = None, timeout: float = 15.0):
        self.api_dir = Path(api_dir).expanduser() if api_dir else None
        self.api_url = (api_url or '').rstrip('/') + '/' if api_url else None
        self.timeout = timeout
        self._cache: dict[str, object] = {}
        self._records: dict[str, dict] | None = None
        self._source = self._choose_source()

    def _choose_source(self) -> str:
        if self.api_dir:
            return 'directory'
        if self.api_url:
            return 'url'
        if os.environ.get('OCRP_API_DIR'):
            self.api_dir = Path(os.environ['OCRP_API_DIR']).expanduser()
            return 'directory'
        if os.environ.get('OCRP_API_URL'):
            self.api_url = os.environ['OCRP_API_URL'].rstrip('/') + '/'
            return 'url'
        candidates = [
            Path.cwd() / 'api' / 'v1',
            Path.cwd() / '_site' / 'api' / 'v1',
            Path(__file__).resolve().parents[2] / 'api' / 'v1',
            Path(__file__).resolve().parents[2] / '_site' / 'api' / 'v1',
        ]
        for candidate in candidates:
            if (candidate / 'policies.json').is_file():
                self.api_dir = candidate
                return 'directory'
        self.api_url = DEFAULT_API_URL
        return 'url'

    def _read(self, relative: str) -> dict:
        cache_key = f'file:{relative}'
        if cache_key in self._cache:
            return self._cache[cache_key]  # type: ignore[return-value]
        if self._source == 'directory':
            path = (self.api_dir or Path('.')) / relative
            try:
                data = json.loads(path.read_text(encoding='utf-8'))
            except FileNotFoundError as exc:
                raise DataSourceError(
                    f'OCRP API file not found: {path}. Run `python scripts/build_knowledge.py` '
                    'or set OCRP_API_DIR / OCRP_API_URL.'
                ) from exc
            except (OSError, ValueError) as exc:
                raise DataSourceError(f'Could not read OCRP API file {path}: {exc}') from exc
        else:
            url = urljoin(self.api_url or DEFAULT_API_URL, relative)
            try:
                request = Request(url, headers={'User-Agent': 'ocrap-mcp/0.1'})
                with urlopen(request, timeout=self.timeout) as response:  # noqa: S310 - fixed configured URL
                    data = json.loads(response.read().decode('utf-8'))
            except (HTTPError, URLError, TimeoutError, ValueError) as exc:
                raise DataSourceError(f'Could not read OCRP API at {url}: {exc}') from exc
        self._cache[cache_key] = data
        return data

    def _index(self) -> dict:
        return self._read('policies.json')

    def _taxonomy(self) -> dict:
        return self._read('taxonomy.json')

    def _ideas(self) -> dict:
        return self._read('ideas.json')

    def _graph(self) -> dict:
        return self._read('graph.json')

    def policy_index(self) -> list[dict]:
        return list(self._index().get('policies', []))

    def _all_records(self) -> dict[str, dict]:
        if self._records is None:
            records = {}
            for item in self.policy_index():
                slug = item.get('slug') or item.get('id')
                if not slug:
                    continue
                records[slug] = self._read(f'policies/{slug}.json')
            self._records = records
        return self._records

    def _record(self, slug: str) -> dict:
        records = self._all_records()
        if slug not in records:
            raise KeyError(f'Unknown policy slug: {slug}')
        return records[slug]

    def taxonomy(self, facet: str | None = None) -> dict:
        taxonomy = self._taxonomy()
        facets = taxonomy.get('facets', {})
        if facet is None:
            return {'schema_version': taxonomy.get('schema_version'), 'version': taxonomy.get('version'), 'facets': facets}
        if facet not in facets:
            raise KeyError(f'Unknown taxonomy facet: {facet}. Available: {", ".join(facets)}')
        return {'facet': facet, **facets[facet]}

    def list_policies(self, sector=None, hazard=None, level=None, instrument=None, impact=None) -> list[dict]:
        filters = {'sectors': sector, 'hazards': hazard, 'levels': level, 'instruments': instrument, 'impacts': impact}
        results = []
        for item in self.policy_index():
            taxonomy = item.get('taxonomy', {})
            if any(value and value not in taxonomy.get(facet, []) for facet, value in filters.items()):
                continue
            results.append(self._summary(item))
        return sorted(results, key=lambda item: item['title'].lower())

    @staticmethod
    def _summary(record: dict) -> dict:
        return {
            'id': record.get('id') or record.get('slug'),
            'slug': record.get('slug') or record.get('id'),
            'title': record.get('title', ''),
            'url': record.get('url', ''),
            'canonical_url': record.get('canonical_url', ''),
            'summary': record.get('summary', ''),
            'status': record.get('status', ''),
            'taxonomy': record.get('taxonomy', {}),
            'tags': record.get('tags', []),
        }

    def get_policy(self, slug: str) -> dict:
        return self._record(slug)

    @staticmethod
    def _clean_text(markdown: str) -> str:
        text = re.sub(r'```.*?```', ' ', markdown, flags=re.S)
        text = re.sub(r'!\[[^\]]*\]\([^)]*\)', ' ', text)
        text = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', text)
        text = re.sub(r'[#>*_`|]+', ' ', text)
        return re.sub(r'\s+', ' ', text).strip()

    @staticmethod
    def _excerpt(record: dict, terms: list[str]) -> str:
        content = PolicyStore._clean_text(record.get('content_markdown', ''))
        lowered = content.lower()
        positions = [lowered.find(term) for term in terms if lowered.find(term) >= 0]
        if positions:
            position = min(positions)
            start = max(0, position - 120)
            end = min(len(content), position + 220)
            return ('…' if start else '') + content[start:end] + ('…' if end < len(content) else '')
        summary = record.get('summary', '')
        return summary[:320] + ('…' if len(summary) > 320 else '')

    def search_policies(self, query: str, sector=None, hazard=None, level=None, instrument=None, impact=None, limit: int = 10) -> list[dict]:
        terms = [term for term in re.findall(r'[a-z0-9][a-z0-9-]*', query.lower()) if len(term) > 1]
        limit = max(1, min(int(limit or 10), 50))
        if not terms:
            return self.list_policies(sector, hazard, level, instrument, impact)[:limit]
        filters = {'sectors': sector, 'hazards': hazard, 'levels': level, 'instruments': instrument, 'impacts': impact}
        scored = []
        for item in self.policy_index():
            taxonomy = item.get('taxonomy', {})
            if any(value and value not in taxonomy.get(facet, []) for facet, value in filters.items()):
                continue
            record = self._record(item.get('slug') or item['id'])
            title = record.get('title', '').lower()
            summary = record.get('summary', '').lower()
            keywords = ' '.join(str(keyword) for keyword in record.get('keywords', [])).lower()
            tags = ' '.join(tag.get('label', '') for tag in record.get('tags', [])).lower()
            content = self._clean_text(record.get('content_markdown', '')).lower()
            score = 0
            matched_terms = 0
            for term in terms:
                term_score = 0
                if term in title:
                    term_score += 50
                if term in summary:
                    term_score += 15
                if term in keywords:
                    term_score += 20
                if term in tags:
                    term_score += 8
                term_score += min(content.count(term), 10) * 2
                if term_score:
                    matched_terms += 1
                score += term_score
            if matched_terms:
                # Prefer records that match more of the query terms.
                score += matched_terms * 10
                scored.append((score, record))
        scored.sort(key=lambda pair: (-pair[0], pair[1].get('title', '').lower()))
        results = []
        for score, record in scored[:limit]:
            summary = self._summary(record)
            summary.update({
                'score': score,
                'excerpt': self._excerpt(record, terms),
                'license': record.get('license', ''),
                'attribution': record.get('attribution', ''),
            })
            results.append(summary)
        return results

    def related_policies(self, slug: str, limit: int = 10) -> dict:
        record = self._record(slug)
        related = record.get('related_policies', [])[:max(1, min(int(limit or 10), 50))]
        return {
            'policy': {'slug': slug, 'title': record.get('title', ''), 'url': record.get('url', ''), 'canonical_url': record.get('canonical_url', '')},
            'related_policies': related,
            'note': 'Relations are generated from explicit related_policies plus shared taxonomy, sources and keywords. Check the source policy before relying on a connection.',
        }

    def search_ideas(self, query: str = '', status: str | None = None, related_policy: str | None = None) -> list[dict]:
        ideas = self._ideas().get('ideas', [])
        terms = [term for term in re.findall(r'[a-z0-9][a-z0-9-]*', (query or '').lower()) if len(term) > 1]
        results = []
        for idea in ideas:
            if status and idea.get('status') != status:
                continue
            if related_policy and related_policy not in idea.get('related_policies', []):
                continue
            haystack = ' '.join([
                str(idea.get('title', '')), str(idea.get('summary', '')),
                str(idea.get('problem', '')), str(idea.get('proposed_action', '')),
                str(idea.get('content_markdown', '')),
            ]).lower()
            if terms and not all(term in haystack for term in terms):
                continue
            results.append({
                'id': idea.get('id'), 'slug': idea.get('slug'), 'title': idea.get('title', ''),
                'url': idea.get('url', ''), 'canonical_url': idea.get('canonical_url', ''),
                'status': idea.get('status', ''), 'summary': idea.get('summary', ''),
                'related_policies': idea.get('related_policies', []), 'taxonomy': idea.get('taxonomy', {}),
            })
        return results

    def get_idea(self, slug: str) -> dict:
        for idea in self._ideas().get('ideas', []):
            if idea.get('slug') == slug or idea.get('id') == slug:
                return idea
        raise KeyError(f'Unknown idea slug: {slug}')

    def graph(self) -> dict:
        return self._graph()
