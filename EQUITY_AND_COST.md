# Equity and cost in policies

Policy pages render a consistent **Equity and cost** summary when the frontmatter contains any of these optional fields:

```yaml
equity_mechanism:
  - "Specific equity safeguard or mechanism"
cost_considerations:
  - "Specific cost, funding, or affordability consideration"
fiscal_profile:
  cost_range: medium
  cost_type: public and private investment
```

The shared include `_includes/policy-equity-cost.html` renders:

- **Equity mechanisms** from `equity_mechanism`
- **Cost considerations** from `cost_considerations`
- **Cost profile** from `fiscal_profile.cost_range` and `fiscal_profile.cost_type`

The knowledge build validates that these fields have the expected types and exposes them in the policy JSON API.

## Content rules

- Use only claims already supported by the policy text or its sources. Do not invent cost figures, savings, or affordability thresholds.
- Keep the structured summary short; the policy body remains the detailed source.
- If a policy discusses affordability, tenants, low-income residents, or funding, add a standardized summary and ensure the body has an explicit equity/cost discussion.
- Prefer concrete mechanisms (who is protected, what funding exists, what cost is avoided) over generic statements.

The taxonomy already tags relevant policies with the `affordability` and `equity` impact terms. Those tags also generate topic hubs, so readers can browse comparable policies across the library.
