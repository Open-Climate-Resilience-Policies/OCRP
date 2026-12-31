# Policy taxonomy and knowledge layer

Policy content and metadata live in `_policies/*.md`. The controlled vocabulary lives in
`data/taxonomy.yaml`. A build step turns both into the site's knowledge layer:

```bash
python3 scripts/build_knowledge.py
```

This writes generated files that are intentionally git-ignored:

- `_data/knowledge.json` — data used by Jekyll templates for policy pages, topic hubs and library facets
- `api/v1/policies.json` and `api/v1/policies/<slug>.json` — versioned policy API
- `api/v1/taxonomy.json` — facets, terms, counts and topic URLs
- `api/v1/graph.json` — policies, taxonomy terms, sources and typed relationships
- `api/v1/ideas.json` — curated ideas and proposals
- `api/v1/schema/*.json` — JSON Schemas for the API records
- `topics/` — generated topic hub pages and the topic index

Run the build before `bundle exec jekyll build`, `bundle exec jekyll serve`, or any
test that uses the generated pages. The GitHub Actions workflows do this automatically.

## Facets

Each policy has a `taxonomy:` block with stable lowercase term IDs:

```yaml
taxonomy:
  sectors: [energy, buildings]
  hazards: [extreme-heat, energy-security]
  levels: [municipal, regional]
  instruments: [mandate-standard, planning-target]
  impacts: [health, climate-resilience]
```

The facets are:

- **sectors** — the system the policy acts on
- **hazards** — the climate hazard, environmental pressure or governance problem addressed
- **levels** — the level(s) of government that can adopt or implement the policy
- **instruments** — the main mechanism used to change behaviour
- **impacts** — intended outcomes and co-benefits

Term IDs, labels, descriptions, and legacy-value aliases are defined in
`data/taxonomy.yaml`. Add a term there first, then use its ID in a policy. Unknown IDs,
missing required facets, invalid `related_policies` slugs and invalid idea statuses fail
the build.

## Relationships and topic hubs

- `related_policies` is a list of canonical policy **slugs**. Explicit links are given the
  highest weight in related-policy ordering and are treated as reciprocal for discovery.
- `scripts/build_knowledge.py` adds lower-weight edges from shared taxonomy terms, shared
  official sources and shared keywords.
- Every used taxonomy term gets a generated topic hub at
  `/topics/<facet>/<term-id>/`. Policy pages link their taxonomy tags to these hubs.
- The topic index at `/topics/` groups terms by facet.

## Legacy metadata

Existing fields such as `policy_category`, `hazard_type`, `implementation_level`,
`policy_area` and `level_of_government_applicability` are retained for compatibility but
are deprecated. New work should use the canonical `taxonomy:` block. The migration helper
`scripts/migrate_taxonomy.py` maps legacy values via `data/taxonomy.yaml` and can be rerun
safely.

## Validation

```bash
python3 scripts/validate_registry.py
python3 scripts/build_knowledge.py
python3 -m unittest discover -s tests/scripts
```

The API files validate against the schemas in `data/schema/v1/`. A hosted GraphQL service
is not required for this read-only data; the JSON contract is designed to be consumed by
the site, the MCP server, and any future query layer.
