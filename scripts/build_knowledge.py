#!/usr/bin/env python3
"""Build the OCRP knowledge layer from policy Markdown and taxonomy metadata.

Outputs (all generated; see .gitignore):
  _data/knowledge.json              data consumed by Jekyll templates
  api/v1/policies.json              policy index
  api/v1/policies/<slug>.json       full policy records
  api/v1/taxonomy.json              taxonomy terms and policy counts
  api/v1/graph.json                 policies, terms, sources and typed edges
  api/v1/ideas.json                 curated ideas/proposals
  topics/<facet>/<term>.md          generated topic hub pages
  topics/index.md                   topic index

Run before `jekyll build`.
"""
from __future__ import annotations

from collections import defaultdict
from hashlib import sha1
import json
from pathlib import Path
import sys
import yaml

ROOT = Path(__file__).resolve().parent.parent
POLICY_DIR = ROOT / '_policies'
IDEA_DIR = ROOT / '_ideas'
TAXONOMY_FILE = ROOT / 'data' / 'taxonomy.yaml'
SCHEMA_DIR = ROOT / 'data' / 'schema' / 'v1'
DATA_FILE = ROOT / '_data' / 'knowledge.json'
API_DIR = ROOT / 'api' / 'v1'
TOPIC_DIR = ROOT / 'topics'
SCHEMA_VERSION = '1.0'
IDEA_STATUSES = {'seed', 'exploring', 'proposed', 'adopted', 'parked', 'rejected'}
FACETS = ('sectors', 'hazards', 'levels', 'instruments', 'impacts')


def load_taxonomy(path=TAXONOMY_FILE):
    data = yaml.safe_load(Path(path).read_text(encoding='utf-8'))
    if data.get('version') != 1:
        raise ValueError('taxonomy version must be 1')
    for facet in FACETS:
        if facet not in data.get('facets', {}):
            raise ValueError(f'taxonomy missing facet: {facet}')
        if not data['facets'][facet].get('terms'):
            raise ValueError(f'taxonomy facet has no terms: {facet}')
    return data


def split_frontmatter(text):
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != '---':
        raise ValueError('missing opening frontmatter delimiter')
    for i in range(1, len(lines)):
        if lines[i].strip() == '---':
            return ''.join(lines[1:i]), ''.join(lines[i + 1:])
    raise ValueError('missing closing frontmatter delimiter')


def read_markdown(path):
    fm_text, body = split_frontmatter(path.read_text(encoding='utf-8'))
    fm = yaml.safe_load(fm_text) or {}
    return fm, body


def validate_media(slug, fm, errors):
    """Validate optional policy media and its explicit alt-text decision."""
    media = fm.get('media')
    if media is None:
        return []
    if not isinstance(media, list):
        errors.append(f'{slug}: media must be a list')
        return []
    placeholders = {
        'alt', 'image', 'photo', 'picture', 'graphic', 'diagram',
        'thumbnail', 'tbd', 'todo', 'null', 'undefined', 'decorative', 'spacer',
    }
    for index, item in enumerate(media):
        prefix = f'{slug}: media[{index}]'
        if not isinstance(item, dict):
            errors.append(f'{prefix} must be an object')
            continue
        url = item.get('url')
        if not isinstance(url, str) or not url.strip():
            errors.append(f'{prefix}.url is required')
        if 'alt' not in item:
            errors.append(
                f'{prefix}.alt is required even for decorative images: use alt: "" to make the decorative decision explicit'
            )
        elif not isinstance(item.get('alt'), str):
            errors.append(f'{prefix}.alt must be a string')
        else:
            alt = item['alt'].strip()
            if alt.lower() in placeholders:
                errors.append(f'{prefix}.alt is a placeholder or missing; describe the image or use alt: "" if it is decorative')
            if isinstance(url, str) and url and alt.lower() == Path(url).name.lower():
                errors.append(f'{prefix}.alt must not repeat the filename')
        for field in ('caption', 'credit', 'description'):
            if field in item and not isinstance(item[field], str):
                errors.append(f'{prefix}.{field} must be a string')
        for field in ('width', 'height'):
            if field in item and (
                not isinstance(item[field], int) or isinstance(item[field], bool) or item[field] <= 0
            ):
                errors.append(f'{prefix}.{field} must be a positive integer')
    return media


def validate_equity_cost(slug, fm, errors):
    """Validate the optional structured equity and cost metadata."""
    for field in ('equity_mechanism', 'cost_considerations'):
        value = fm.get(field)
        if value is None:
            continue
        if not isinstance(value, list):
            errors.append(f'{slug}: {field} must be a list')
            continue
        for index, item in enumerate(value):
            if not isinstance(item, str) or not item.strip():
                errors.append(f'{slug}: {field}[{index}] must be a non-empty string')
    fiscal = fm.get('fiscal_profile')
    if fiscal is not None:
        if not isinstance(fiscal, dict):
            errors.append(f'{slug}: fiscal_profile must be an object')
        else:
            for field in ('cost_range', 'cost_type'):
                value = fiscal.get(field)
                if value is not None and not isinstance(value, str):
                    errors.append(f'{slug}: fiscal_profile.{field} must be a string')


def load_policies(taxonomy, policy_dir=POLICY_DIR, strict=True):
    terms = {facet: set(taxonomy['facets'][facet]['terms']) for facet in FACETS}
    policies = {}
    errors = []
    for path in sorted(Path(policy_dir).glob('*.md')):
        fm, body = read_markdown(path)
        slug = fm.get('slug') or path.stem
        if slug != path.stem:
            errors.append(f'{path.name}: slug {slug!r} does not match filename')
        if slug in policies:
            errors.append(f'duplicate policy slug: {slug}')
        tax = fm.get('taxonomy') or {}
        normalized = {}
        for facet in FACETS:
            values = tax.get(facet) or []
            if not isinstance(values, list):
                errors.append(f'{slug}: taxonomy.{facet} must be a list')
                values = []
            unknown = [value for value in values if value not in terms[facet]]
            if unknown:
                errors.append(f'{slug}: unknown taxonomy.{facet} values: {", ".join(map(str, unknown))}')
            if len(values) != len(set(values)):
                errors.append(f'{slug}: duplicate taxonomy.{facet} values')
            normalized[facet] = [value for value in values if value in terms[facet]]
        for required in ('sectors', 'hazards', 'levels'):
            if not normalized[required]:
                errors.append(f'{slug}: taxonomy.{required} is empty')
        related = fm.get('related_policies') or []
        if not isinstance(related, list):
            errors.append(f'{slug}: related_policies must be a list')
            related = []
        for value in related:
            if not isinstance(value, str):
                errors.append(f'{slug}: related_policies entries must be slugs, got {value!r}')
        if len(related) != len(set(related)):
            errors.append(f'{slug}: duplicate related_policies values')
        if slug in related:
            errors.append(f'{slug}: related_policies contains itself')
        validate_media(slug, fm, errors)
        validate_equity_cost(slug, fm, errors)
        policies[slug] = {
            'slug': slug,
            'file': path,
            'frontmatter': fm,
            'body': body,
            'taxonomy': normalized,
        'related_policies': related,
        'media': fm.get('media') or [],
        'equity_mechanism': fm.get('equity_mechanism') or [],
        'cost_considerations': fm.get('cost_considerations') or [],
        'fiscal_profile': fm.get('fiscal_profile') or {},
        }
    for slug, policy in policies.items():
        for related in policy['related_policies']:
            if related not in policies:
                errors.append(f'{slug}: related_policies references unknown policy {related!r}')
    if errors and strict:
        raise ValueError('\n'.join(errors))
    return policies, errors


def load_ideas(policy_slugs, taxonomy, idea_dir=IDEA_DIR, strict=True):
    ideas = []
    errors = []
    if not Path(idea_dir).exists():
        return ideas, errors
    terms = {facet: set(taxonomy['facets'][facet]['terms']) for facet in FACETS}
    for path in sorted(Path(idea_dir).glob('*.md')):
        fm, body = read_markdown(path)
        slug = fm.get('slug') or path.stem
        if slug != path.stem:
            errors.append(f'{path.name}: idea slug {slug!r} does not match filename')
        status = fm.get('status')
        if status not in IDEA_STATUSES:
            errors.append(f'{slug}: unknown idea status {status!r}')
        if not fm.get('title'):
            errors.append(f'{slug}: idea needs a title')
        related = fm.get('related_policies') or []
        for related_slug in related:
            if related_slug not in policy_slugs:
                errors.append(f'{slug}: related_policies references unknown policy {related_slug!r}')
        tax = fm.get('taxonomy') or {}
        normalized = {}
        for facet in FACETS:
            values = tax.get(facet) or []
            unknown = [value for value in values if value not in terms[facet]]
            if unknown:
                errors.append(f'{slug}: unknown taxonomy.{facet} values: {", ".join(map(str, unknown))}')
            normalized[facet] = [value for value in values if value in terms[facet]]
        ideas.append({
            'slug': slug,
            'frontmatter': fm,
            'body': body,
            'taxonomy': normalized,
            'related_policies': related,
            'url': f'/ideas/{slug}/',
        })
    if errors and strict:
        raise ValueError('\n'.join(errors))
    return ideas, errors


def term_url(facet, term_id):
    return f'/topics/{facet}/{term_id}/'


def build_terms(taxonomy, policies):
    terms = {}
    for facet in FACETS:
        terms[facet] = {}
        for term_id, definition in taxonomy['facets'][facet]['terms'].items():
            members = sorted(
                (p['frontmatter'].get('title', slug), slug)
                for slug, p in policies.items() if term_id in p['taxonomy'][facet]
            )
            terms[facet][term_id] = {
                'id': term_id,
                'label': definition.get('label', term_id),
                'description': definition.get('description', ''),
                'url': term_url(facet, term_id),
                'policies': [slug for _, slug in members],
                'count': len(members),
            }
    return terms


def build_related(policies, taxonomy, terms):
    titles = {slug: p['frontmatter'].get('title', slug) for slug, p in policies.items()}
    urls = {slug: f'/policies/{slug}/' for slug in policies}
    scores = defaultdict(float)
    reasons = defaultdict(list)
    explicit = set()

    def add_reason(a, b, reason):
        if reason not in reasons[(a, b)]:
            reasons[(a, b)].append(reason)

    slugs = sorted(policies)
    for index, a in enumerate(slugs):
        for b in slugs[index + 1:]:
            # Explicit links are symmetric for discovery, even if only one side lists them.
            if b in policies[a]['related_policies'] or a in policies[b]['related_policies']:
                scores[(a, b)] += 100
                add_reason(a, b, 'Explicitly related')
                explicit.add((a, b, 'explicit'))
            for facet in ('sectors', 'hazards', 'levels', 'instruments', 'impacts'):
                shared = set(policies[a]['taxonomy'][facet]) & set(policies[b]['taxonomy'][facet])
                weight = {'sectors': 3, 'hazards': 5, 'levels': 1, 'instruments': 2, 'impacts': 2}[facet]
                for term_id in sorted(shared):
                    scores[(a, b)] += weight
                    label = terms[facet][term_id]['label']
                    add_reason(a, b, f'Shared {facet[:-1]}: {label}')
            # Shared official sources are a strong evidence-based relationship.
            for source_a in policies[a]['frontmatter'].get('official_sources') or []:
                url_a = source_a.get('url') if isinstance(source_a, dict) else None
                for source_b in policies[b]['frontmatter'].get('official_sources') or []:
                    if url_a and source_b.get('url') == url_a:
                        scores[(a, b)] += 4
                        add_reason(a, b, 'Shared official source')
                        break
            shared_keywords = {str(k).lower() for k in policies[a]['frontmatter'].get('keywords') or []} & {
                str(k).lower() for k in policies[b]['frontmatter'].get('keywords') or []
            }
            for keyword in sorted(shared_keywords):
                scores[(a, b)] += 1
                add_reason(a, b, f'Shared keyword: {keyword}')

    related = {slug: [] for slug in slugs}
    for (a, b), score in sorted(scores.items(), key=lambda item: (-item[1], item[0])):
        if score <= 0:
            continue
        for source, target in ((a, b), (b, a)):
            related[source].append({
                'slug': target,
                'title': titles[target],
                'url': urls[target],
                'summary': policies[target]['frontmatter'].get('summary', ''),
                'score': round(score, 2),
                'reasons': reasons[(a, b)],
                'explicit': (a, b, 'explicit') in explicit,
            })
    for slug in related:
        related[slug].sort(key=lambda item: (-item['score'], item['title']))
    return related


def build_graph(policies, taxonomy, terms, related):
    nodes = []
    edges = []
    source_map = {}
    for slug, policy in sorted(policies.items()):
        fm = policy['frontmatter']
        nodes.append({
            'id': f'policy:{slug}', 'type': 'policy', 'slug': slug,
            'label': fm.get('title', slug), 'url': f'/policies/{slug}/',
        })
        for facet in FACETS:
            for term_id in policy['taxonomy'][facet]:
                edges.append({
                    'source': f'policy:{slug}', 'target': f'term:{facet}:{term_id}',
                    'type': 'tagged_with', 'facet': facet, 'weight': 1,
                })
        for source in fm.get('official_sources') or []:
            if not isinstance(source, dict) or not source.get('url'):
                continue
            url = source['url']
            source_id = 'source:' + sha1(url.encode('utf-8')).hexdigest()[:12]
            source_map.setdefault(url, {'id': source_id, 'url': url, 'title': source.get('title') or url, 'policies': []})
            if slug not in source_map[url]['policies']:
                source_map[url]['policies'].append(slug)
            edges.append({'source': f'policy:{slug}', 'target': source_id, 'type': 'cites', 'weight': 1})
    for facet in FACETS:
        for term_id, term in terms[facet].items():
            nodes.append({
                'id': f'term:{facet}:{term_id}', 'type': 'term', 'facet': facet,
                'slug': term_id, 'label': term['label'], 'description': term['description'],
                'url': term['url'],
            })
    for source_id, source in sorted(source_map.items(), key=lambda item: item[1]['id']):
        nodes.append({
            'id': source['id'], 'type': 'source', 'label': source['title'],
            'url': source['url'], 'policies': source['policies'],
        })
    seen_pairs = set()
    for slug in sorted(related):
        for item in related[slug]:
            pair = tuple(sorted((slug, item['slug'])))
            if pair in seen_pairs:
                continue
            seen_pairs.add(pair)
            edges.append({
                'source': f'policy:{pair[0]}', 'target': f'policy:{pair[1]}',
                'type': 'related_to', 'weight': item['score'], 'reasons': item['reasons'],
                'explicit': item['explicit'],
            })
    return {
        'schema_version': SCHEMA_VERSION,
        'nodes': sorted(nodes, key=lambda node: node['id']),
        'edges': edges,
    }, source_map


def build_policy_data(policies, terms, related):
    items = {}
    for slug, policy in sorted(policies.items()):
        fm = policy['frontmatter']
        tags = []
        for facet in FACETS:
            for term_id in policy['taxonomy'][facet]:
                term = terms[facet][term_id]
                tags.append({'facet': facet, 'id': term_id, 'label': term['label'], 'url': term['url']})
        items[slug] = {
            'id': slug,
            'slug': slug,
            'title': fm.get('title', slug),
            'url': f'/policies/{slug}/',
            'summary': fm.get('summary', ''),
            'status': fm.get('status') or 'Published',
            'type': fm.get('type', ''),
            'keywords': fm.get('keywords') or [],
            'taxonomy': policy['taxonomy'],
            'tags': tags,
            'related': related[slug][:6],
            'related_all': related[slug],
            'official_source_count': len(fm.get('official_sources') or []),
            'background_reading_count': len(fm.get('background_reading') or []),
            'media_count': len(fm.get('media') or []),
            'date': str(fm.get('date', '')),
            'jurisdiction': fm.get('jurisdiction', ''),
        }
    return items


def api_policy_record(policy, terms, related, taxonomy):
    fm = policy['frontmatter']
    slug = policy['slug']
    sources = []
    for source in fm.get('official_sources') or []:
        if isinstance(source, dict):
            sources.append({key: source.get(key) for key in ('url', 'title', 'accessed', 'note') if key in source})
    background = []
    for source in fm.get('background_reading') or []:
        if isinstance(source, dict):
            background.append({key: source.get(key) for key in ('url', 'title', 'accessed') if key in source})
    return {
        'schema_version': SCHEMA_VERSION,
        'id': slug,
        'slug': slug,
        'title': fm.get('title', slug),
        'url': f'/policies/{slug}/',
        'canonical_url': f'https://ocrap.net/policies/{slug}/',
        'summary': fm.get('summary', ''),
        'status': fm.get('status') or 'Published',
        'type': fm.get('type', ''),
        'jurisdiction': fm.get('jurisdiction', ''),
        'date': str(fm.get('date', '')),
        'keywords': fm.get('keywords') or [],
        'taxonomy': policy['taxonomy'],
        'tags': [
            {'facet': facet, 'id': term_id, 'label': terms[facet][term_id]['label'], 'url': terms[facet][term_id]['url']}
            for facet in FACETS for term_id in policy['taxonomy'][facet]
        ],
        'related_policies': related[slug],
        'official_sources': sources,
        'background_reading': background,
        'media': fm.get('media') or [],
        'equity_mechanism': fm.get('equity_mechanism') or [],
        'cost_considerations': fm.get('cost_considerations') or [],
        'fiscal_profile': fm.get('fiscal_profile') or {},
        'content_markdown': policy['body'],
        'license': 'CC BY 4.0',
        'attribution': 'Open Climate Resilience Policies (OCRP)',
        'disclaimer': 'Model policy, not legal advice. Verify sources and adapt to local law.',
    }


def build_api(policies, taxonomy, terms, related, graph, ideas):
    index = []
    records = {}
    for slug, policy in sorted(policies.items()):
        record = api_policy_record(policy, terms, related, taxonomy)
        records[slug] = record
        index.append({key: value for key, value in record.items() if key != 'content_markdown'})
    tax_api = {
        'schema_version': SCHEMA_VERSION,
        'version': taxonomy.get('version', 1),
        'facets': {
            facet: {
                'label': taxonomy['facets'][facet].get('label', facet),
                'description': taxonomy['facets'][facet].get('description', ''),
                'terms': terms[facet],
            } for facet in FACETS
        },
    }
    ideas_api = []
    for idea in ideas:
        fm = idea['frontmatter']
        ideas_api.append({
            'schema_version': SCHEMA_VERSION,
            'id': idea['slug'],
            'slug': idea['slug'],
            'title': fm.get('title', idea['slug']),
            'url': idea['url'],
            'canonical_url': f'https://ocrap.net{idea["url"]}',
            'status': fm.get('status'),
            'summary': fm.get('summary', ''),
            'problem': fm.get('problem', ''),
            'proposed_action': fm.get('proposed_action', ''),
            'related_policies': idea['related_policies'],
            'taxonomy': idea['taxonomy'],
            'sources': fm.get('sources') or [],
            'discussion_url': fm.get('discussion_url', ''),
            'issue_url': fm.get('issue_url', ''),
            'owner': fm.get('owner', ''),
            'created': str(fm.get('created', '')),
            'updated': str(fm.get('updated', '')),
            'content_markdown': idea['body'],
        })
    return {
        'index': {'schema_version': SCHEMA_VERSION, 'count': len(index), 'policies': index},
        'policies': records,
        'taxonomy': tax_api,
        'graph': graph,
        'ideas': {'schema_version': SCHEMA_VERSION, 'count': len(ideas_api), 'ideas': ideas_api},
    }


def render_topic_pages(taxonomy, terms, policies, related, idea_records, topic_dir=TOPIC_DIR):
    topic_dir = Path(topic_dir)
    topic_dir.mkdir(parents=True, exist_ok=True)
    titles = {slug: p['frontmatter'].get('title', slug) for slug, p in policies.items()}
    summaries = {slug: p['frontmatter'].get('summary', '') for slug, p in policies.items()}
    generated = []
    index_lines = [
        '---', 'layout: default', 'title: Topics',
        'summary: Browse climate resilience policies by sector, hazard, implementation level, policy instrument, and impact.',
        'permalink: /topics/', '---', '',
        '# Topics', '',
        'Browse the policy library by the concepts it addresses. Each topic page lists the policies tagged with that concept and related topics.', '',
    ]
    for facet in FACETS:
        facet_label = taxonomy['facets'][facet].get('label', facet)
        index_lines.extend([f'## {facet_label}', ''])
        active = [term for term in terms[facet].values() if term['count']]
        for term in active:
            index_lines.append(f"- [{term['label']}]({term['url']}) — {term['count']} polic{'y' if term['count'] == 1 else 'ies'}")
        index_lines.append('')
        for term in active:
            term_id = term['id']
            out = topic_dir / facet / f'{term_id}.md'
            out.parent.mkdir(parents=True, exist_ok=True)
            lines = [
                '---', 'layout: default',
                f'title: {json.dumps(term["label"], ensure_ascii=False)}',
                f'summary: {json.dumps(term["description"], ensure_ascii=False)}',
                f'permalink: {term["url"]}',
                '---', '',
                f'# {term["label"]}', '',
                f'{term["description"]}', '',
                f'**{term["count"]} polic{"y" if term["count"] == 1 else "ies"}** in this topic.', '',
                '## Policies', '',
            ]
            for slug in term['policies']:
                lines.append(f'- [{titles[slug]}](/policies/{slug}/) — {summaries[slug]}')
            lines.append('')
            related_terms = []
            for other_facet in FACETS:
                for other in terms[other_facet].values():
                    if other['id'] == term_id and other_facet == facet:
                        continue
                    shared = len(set(other['policies']) & set(term['policies']))
                    if shared:
                        related_terms.append((shared, other['label'], other['url']))
            related_terms.sort(key=lambda item: (-item[0], item[1]))
            seen = set()
            lines.extend(['## Related topics', ''])
            for shared, label, url in related_terms:
                if url in seen:
                    continue
                seen.add(url)
                lines.append(f'- [{label}]({url}) — {shared} shared polic{"y" if shared == 1 else "ies"}')
                if len(seen) >= 8:
                    break
            if not seen:
                lines.append('No related topics yet.')
            related_ideas = [
                idea for idea in idea_records
                if term_id in idea['taxonomy'].get(facet, [])
            ]
            if related_ideas:
                lines.extend(['', '## Related ideas', ''])
                for idea in related_ideas:
                    lines.append(f'- [{idea["frontmatter"].get("title", idea["slug"])}]({idea["url"]}) — {idea["frontmatter"].get("status", "")}')
            lines.extend(['', '[Back to the Policy Library](/policies/)'])
            out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
            generated.append(str(out.relative_to(ROOT)))
    (topic_dir / 'index.md').write_text('\n'.join(index_lines) + '\n', encoding='utf-8')
    generated.append(str((topic_dir / 'index.md').relative_to(ROOT)))
    return generated


def write_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False, sort_keys=False) + '\n', encoding='utf-8')


def build(root=ROOT):
    root = Path(root)
    taxonomy = load_taxonomy(root / 'data' / 'taxonomy.yaml')
    policies, policy_errors = load_policies(taxonomy, root / '_policies')
    ideas, idea_errors = load_ideas(set(policies), taxonomy, root / '_ideas')
    terms = build_terms(taxonomy, policies)
    related = build_related(policies, taxonomy, terms)
    graph, source_map = build_graph(policies, taxonomy, terms, related)
    policy_data = build_policy_data(policies, terms, related)
    api = build_api(policies, taxonomy, terms, related, graph, ideas)
    ideas_public = [
        {
            'slug': idea['slug'],
            'title': idea['frontmatter'].get('title', idea['slug']),
            'status': idea['frontmatter'].get('status'),
            'summary': idea['frontmatter'].get('summary', ''),
            'url': idea['url'],
            'related_policies': idea['related_policies'],
            'taxonomy': idea['taxonomy'],
        } for idea in ideas
    ]
    knowledge = {
        'schema_version': SCHEMA_VERSION,
        'taxonomy_version': taxonomy.get('version', 1),
        'facets': {
            facet: {
                'label': taxonomy['facets'][facet].get('label', facet),
                'description': taxonomy['facets'][facet].get('description', ''),
                'terms': terms[facet],
            } for facet in FACETS
        },
        'policies': policy_data,
        'ideas': ideas_public,
    }
    # Write UI data consumed by Jekyll.
    write_json(root / '_data' / 'knowledge.json', knowledge)
    # API output.
    api_dir = root / 'api' / 'v1'
    write_json(api_dir / 'policies.json', api['index'])
    for slug, record in api['policies'].items():
        write_json(api_dir / 'policies' / f'{slug}.json', record)
    write_json(api_dir / 'taxonomy.json', api['taxonomy'])
    write_json(api_dir / 'graph.json', api['graph'])
    write_json(api_dir / 'ideas.json', api['ideas'])
    # Copy schema files into the published tree.
    schema_src = root / 'data' / 'schema' / 'v1'
    if schema_src.exists():
        schema_dest = root / 'api' / 'v1' / 'schema'
        schema_dest.mkdir(parents=True, exist_ok=True)
        for schema in schema_src.glob('*.json'):
            schema_dest.joinpath(schema.name).write_text(schema.read_text(encoding='utf-8'), encoding='utf-8')
    # Topic hubs. The directory is generated, so stale pages are removed first.
    topic_dir = root / 'topics'
    if topic_dir.exists():
        import shutil
        shutil.rmtree(topic_dir)
    generated_topics = render_topic_pages(taxonomy, terms, policies, related, ideas, topic_dir)
    return {
        'policy_count': len(policies),
        'idea_count': len(ideas),
        'term_count': sum(len(terms[facet]) for facet in FACETS),
        'topic_pages': len(generated_topics),
        'source_count': len(source_map),
        'errors': policy_errors + idea_errors,
    }


def main():
    try:
        summary = build(ROOT)
    except ValueError as error:
        print(f'Knowledge build failed:\n{error}', file=sys.stderr)
        raise SystemExit(1)
    print(
        "Built knowledge layer: {policy_count} policies, {idea_count} ideas, "
        "{term_count} terms, {topic_pages} topic pages, {source_count} sources".format(**summary)
    )


if __name__ == '__main__':
    main()
