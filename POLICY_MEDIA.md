# Optional policy media

Policies can include images or diagrams with an optional `media:` array in frontmatter. The shared include renders them after the policy metadata and before the policy body.

```yaml
media:
  - url: /assets/images/example.png
    alt: "Short description of the image content or purpose"
    caption: "Optional visible caption"
    credit: "Optional visible credit"
    description: "Optional detailed equivalent for a chart or diagram"
    width: 1200
    height: 630
```

## Required fields

- `url` — image source.
- `alt` — an **explicit** alt-text decision:
  - Informative image: describe its content or purpose, not its appearance alone.
  - Decorative image: use `alt: ""`; do not omit the field.
  - Do not use filenames, "image"/"photo"/"diagram", or placeholder values.

Optional `caption` and `credit` are visible. For charts, maps, and diagrams, provide a short `alt` plus a visible `description` with the detailed equivalent (values, labels, units, trends, relationships). Do not force all the data into alt text.

The include refuses to render an item whose `alt` key is missing and the knowledge build fails with a specific error. Repeating the filename or using a placeholder alt also fails validation. Empty `alt: ""` is accepted only as a deliberate decorative choice.

## Build check

```bash
python3 scripts/build_knowledge.py
```

The build validates every policy's `media` entries and exposes the same media metadata in the policy API.
