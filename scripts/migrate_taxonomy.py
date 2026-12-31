#!/usr/bin/env python3
"""Add canonical taxonomy blocks to policy frontmatter.

This is a one-off/rerunnable migration helper. Legacy free-text metadata stays
for compatibility while the generated `taxonomy:` block becomes the source used
by the site, relationship graph and API.
"""
import argparse
import os
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
POLICY_DIR = ROOT / '_policies'
TAXONOMY = ROOT / 'data' / 'taxonomy.yaml'

SECTOR_OVERRIDES = {
    'balcony-solar-shade': ['energy', 'buildings', 'environment'],
    'frequency-first-transit': ['transport'],
    'sea-level': ['environment', 'water', 'land-use', 'infrastructure'],
    'solar-parking': ['energy', 'transport'],
    'time-health-safety-act': ['health', 'governance'],
    'urban-heat-model': ['environment', 'health', 'infrastructure'],
    'virtual-power-plant': ['energy'],
    'wetlands': ['environment', 'water', 'land-use'],
}
HAZARD_OVERRIDES = {
    'balcony-solar-shade': ['extreme-heat', 'energy-security'],
    'frequency-first-transit': ['congestion', 'greenhouse-gas-emissions'],
    'sea-level': ['flooding', 'climate-resilience'],
    'time-health-safety-act': ['public-health', 'safety', 'greenhouse-gas-emissions'],
    'urban-heat-model': ['extreme-heat'],
    'virtual-power-plant': ['energy-security', 'greenhouse-gas-emissions'],
    'wetlands': ['biodiversity-loss', 'flooding', 'climate-resilience'],
}
LEVEL_OVERRIDES = {
    'balcony-solar-shade': ['municipal', 'regional'],
    'frequency-first-transit': ['municipal'],
    'sea-level': ['municipal', 'regional', 'national'],
    'time-health-safety-act': ['national'],
    'urban-heat-model': ['municipal', 'regional'],
    'virtual-power-plant': ['municipal', 'regional'],
    'wetlands': ['municipal', 'regional', 'national'],
}
INSTRUMENTS = {
    '15-minute-city-model': ['zoning-land-use', 'planning-target'],
    'balcony-solar-shade': ['mandate-standard', 'zoning-land-use'],
    'biodiversity-corridors-rewilding': ['planning-target', 'zoning-land-use'],
    'building-performance-standards': ['mandate-standard', 'disclosure-reporting'],
    'circular-construction-model': ['mandate-standard', 'disclosure-reporting', 'procurement'],
    'community-retrofit-aggregation': ['subsidy-financing', 'disclosure-reporting'],
    'congestion-pricing-nyc-model': ['pricing'],
    'cool-pavement': ['mandate-standard', 'procurement'],
    'coop-cohousing': ['zoning-land-use', 'planning-target'],
    'data-center-constraints': ['mandate-standard', 'disclosure-reporting'],
    'dynamic-design-standard': ['mandate-standard', 'planning-target'],
    'dynamic-urban-access-zones': ['pricing', 'planning-target'],
    'e-waste': ['mandate-standard', 'disclosure-reporting'],
    'eco-roof-energy-resilience-mandate': ['mandate-standard', 'zoning-land-use'],
    'food-and-organic-waste': ['mandate-standard', 'procurement'],
    'frequency-first-transit': ['planning-target', 'subsidy-financing'],
    'geothermal-workforce-reuse': ['subsidy-financing', 'workforce-training'],
    'green-procurement': ['procurement', 'disclosure-reporting'],
    'green-roofs-sponge-city-model': ['mandate-standard', 'zoning-land-use'],
    'healthy-home': ['mandate-standard', 'disclosure-reporting'],
    'reclaim-nighttime': ['mandate-standard', 'planning-target'],
    'right-to-charge': ['mandate-standard', 'zoning-land-use'],
    'sea-level': ['zoning-land-use', 'disclosure-reporting', 'planning-target'],
    'self-enforcing-streets': ['mandate-standard', 'planning-target'],
    'solar-parking': ['mandate-standard', 'zoning-land-use'],
    'thermal-energy-network': ['planning-target', 'subsidy-financing'],
    'time-health-safety-act': ['mandate-standard'],
    'urban-forest-management-model': ['planning-target', 'mandate-standard'],
    'urban-heat-model': ['planning-target', 'mandate-standard'],
    'urban-lawn-watering-model': ['mandate-standard', 'pricing'],
    'virtual-power-plant': ['pricing', 'subsidy-financing'],
    'wetlands': ['mandate-standard', 'planning-target'],
}


def load_taxonomy():
    return yaml.safe_load(TAXONOMY.read_text(encoding='utf-8'))


def split_frontmatter(text):
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != '---':
        raise ValueError('Missing opening frontmatter delimiter')
    for i in range(1, len(lines)):
        if lines[i].strip() == '---':
            return lines, i
    raise ValueError('Missing closing frontmatter delimiter')


def read_policy(path):
    text = path.read_text(encoding='utf-8')
    lines, end = split_frontmatter(text)
    fm = yaml.safe_load(''.join(lines[1:end])) or {}
    body = ''.join(lines[end + 1:])
    return lines, end, fm, body


def sorted_values(facet, values, taxonomy):
    order = list(taxonomy['facets'][facet]['terms'])
    return [v for v in order if v in set(values)]


def map_list(values, facet, taxonomy):
    aliases = {str(k).strip().lower(): v for k, v in taxonomy.get('legacy_aliases', {}).get(facet, {}).items()}
    out = set()
    if isinstance(values, str):
        values = [values]
    for value in values or []:
        key = str(value).strip().lower()
        if key in aliases:
            out.update(aliases[key])
        elif key in taxonomy['facets'][facet]['terms']:
            out.add(key)
        else:
            raise ValueError(f'Unmapped {facet} value: {value!r}')
    return sorted_values(facet, out, taxonomy)


def derive_taxonomy(slug, fm, taxonomy):
    sectors = SECTOR_OVERRIDES.get(slug)
    if sectors is None:
        sectors = map_list(fm.get('policy_category') or fm.get('policy_area'), 'sectors', taxonomy)
    hazards = HAZARD_OVERRIDES.get(slug) or map_list(fm.get('hazard_type'), 'hazards', taxonomy)
    levels = LEVEL_OVERRIDES.get(slug)
    if levels is None:
        levels = map_list(fm.get('implementation_level') or fm.get('level_of_government_applicability'), 'levels', taxonomy)
    instruments = INSTRUMENTS.get(slug, [])
    impacts = set()
    for hazard in hazards:
        impacts.update(taxonomy['facets']['hazards']['terms'][hazard].get('impacts', []))
    return {
        'sectors': sorted_values('sectors', sectors, taxonomy),
        'hazards': sorted_values('hazards', hazards, taxonomy),
        'levels': sorted_values('levels', levels, taxonomy),
        'instruments': sorted_values('instruments', instruments, taxonomy),
        'impacts': sorted_values('impacts', impacts, taxonomy),
    }


def taxonomy_block(tax):
    lines = ['taxonomy:\n']
    for facet in ('sectors', 'hazards', 'levels', 'instruments', 'impacts'):
        lines.append(f'  {facet}:\n')
        for value in tax[facet]:
            lines.append(f'    - {value}\n')
    return ''.join(lines)


def strip_existing_taxonomy(lines, end):
    start = None
    for i in range(1, end):
        if lines[i].startswith('taxonomy:'):
            start = i
            break
    if start is None:
        return lines, end
    finish = start + 1
    while finish < end and (lines[finish].startswith(' ') or lines[finish].startswith('\t')):
        finish += 1
    new_lines = lines[:start] + lines[finish:]
    return new_lines, end - (finish - start)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true', help='report files that would change, but do not write')
    args = parser.parse_args()
    taxonomy = load_taxonomy()
    changed = []
    for path in sorted(POLICY_DIR.glob('*.md')):
        lines, end, fm, body = read_policy(path)
        slug = fm.get('slug') or path.stem
        if slug not in INSTRUMENTS:
            raise ValueError(f'Missing policy instrument mapping for {slug}')
        tax = derive_taxonomy(slug, fm, taxonomy)
        lines, end = strip_existing_taxonomy(lines, end)
        new_text = ''.join(lines[:end]) + taxonomy_block(tax) + ''.join(lines[end:])
        if new_text != path.read_text(encoding='utf-8'):
            changed.append(slug)
            if not args.check:
                path.write_text(new_text, encoding='utf-8')
    print(f'{len(changed)} policies ' + ('would change' if args.check else 'updated') + ': ' + ', '.join(changed))


if __name__ == '__main__':
    main()
