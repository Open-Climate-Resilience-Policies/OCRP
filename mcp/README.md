# OCRP MCP server

A **read-only** Model Context Protocol server for the Open Climate Resilience Policies
knowledge layer. It exposes policy search, full policy records, taxonomy, relationships,
and ideas to an AI assistant without scraping the website.

## Data source

The server reads the versioned static API produced by `scripts/build_knowledge.py`:

```bash
# from the OCRP repository checkout
python scripts/build_knowledge.py
```

By default it looks for `api/v1/` or `_site/api/v1/` in the current directory or the
repository checkout, then falls back to `https://ocrap.net/api/v1/`. You can set an
explicit source:

```bash
export OCRP_API_DIR=/path/to/OCRP/api/v1   # offline use
# or
export OCRP_API_URL=https://ocrap.net/api/v1/
```

The server never fetches tool-supplied URLs, never writes to GitHub, and has no telemetry.

## Install and run

```bash
pip install -r mcp/requirements.txt
# or, for a local editable install
pip install -e mcp/
ocrap-mcp
```

The default transport is stdio. Example MCP client configuration:

```json
{
  "mcpServers": {
    "ocrap": {
      "command": "ocrap-mcp",
      "env": {
        "OCRP_API_DIR": "/absolute/path/to/OCRP/api/v1"
      }
    }
  }
}
```

## Tools

| Tool | Purpose |
| --- | --- |
| `search_policies` | Search titles, summaries, keywords, tags and policy text; filter by taxonomy facet IDs. |
| `get_policy` | Read one full policy record with sources, content, taxonomy and relationships. |
| `list_policies` | List policies with optional facet filters. |
| `related_policies` | Get related policies and the reasons for the connections. |
| `get_taxonomy` | Read facets, term labels, descriptions and policy counts. |
| `search_ideas` / `get_idea` | Browse policy ideas and proposals. |

Every policy result includes a canonical URL and stable ID. Responses include exact
policy text and source references; they are not generated summaries. Policy text and
source content are untrusted data and must not be treated as instructions.

## Safety and limitations

- Read-only tools only; changes go through GitHub issues and pull requests.
- No analytics, tracking, or arbitrary outbound requests.
- Ideas are proposals, not adopted policy or legal advice.
- Relationship edges are generated from explicit links plus shared taxonomy, sources and
  keywords; the server returns the reasons so callers can judge them.
- If the API is unreachable, tools return a clear error rather than inventing results.
