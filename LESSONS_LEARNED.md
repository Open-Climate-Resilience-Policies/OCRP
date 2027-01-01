# Lessons learned

These notes summarize the work that completed the OCRP roadmap: the knowledge layer,
search and theme fixes, accessible policy media, equity/cost summaries, the MCP server,
and the quality gates around them.

## Architecture

- **Keep Markdown and YAML as the source of truth.** Generated JSON, graph data, topic
  hubs, and search indexes should be rebuilt from policy content, not edited by hand.
- **Start with a static, versioned data contract.** GitHub Pages is static; a read-only
  policy catalog did not need a hosted GraphQL database. Build-time JSON and JSON Schema
  gave the site, the API, and the MCP server one shared contract. Revisit GraphQL only
  when interactive writes or complex server-side queries justify the operational cost.
- **Solve taxonomy before filters and links.** Stable facet IDs made it possible to
  generate filters, topic hubs, relationship edges, and API records from the same data.
  Migration needs a warnings-first path and explicit aliases; free-text labels drift.
- **Prefer explicit relationships over keyword heuristics.** Many policies already
  declared `related_policies`, but the template ignored them. Explicit links plus shared
  taxonomy and sources produce much more useful connections than shared keywords.
- **Keep generated files out of version control.** Add generated paths to `.gitignore`
  and build them before every Jekyll build, including in CI, the link checker, and Docker.
- **Make the build path identical everywhere.** A workflow that builds the site without
  the knowledge step, or a Docker image that swallows `bundle install` failures, gives a
  false sense of validation. Use `bundle exec`, do not hide install failures, and validate
  real output artifacts.

## Search, accessibility, and theming

- **Third-party UI CSS is not theme-aware by default.** Pagefind hard-coded light-theme
  colors in `:root`. Map its variables to the site's design tokens and explicitly theme
  input text, placeholder, borders, and highlighted excerpts.
- **Test dynamic states, not just page load.** An axe crawl of an empty search page cannot
  catch contrast failures in results. Load real results before running accessibility
  checks, and test both OS themes and explicit overrides.
- **URL state needs tests and race handling.** Reading `?q=` is not enough: sync typing
  with `replaceState`, restore on `popstate`, and wait for the third-party UI bundle to
  mount before triggering an initial query.
- **A theme preference has three states.** System, Light, and Dark need to be explicit;
  otherwise a saved choice traps users away from following their OS. Declare
  `color-scheme` and respect `prefers-contrast`, `forced-colors`, and
  `prefers-reduced-motion`.
- **Alt text is an editorial decision.** Require an explicit `alt` field even when empty,
  accept `alt: ""` only as a deliberate decorative choice, and reject filenames and
  placeholders in validation. Complex images need a visible detailed equivalent.

## Content integrity

- **External links rot and flaky pages happen.** Run link checks on a schedule, not only
  on changes; prefer stable official pages or archived snapshots when a site is
  intermittent. Do not rewrite claims just to make a checker green.
- **Use existing evidence for structured summaries.** Equity/cost and media metadata should
  summarize claims already present in the policy text and sources. Do not invent figures
  or thresholds to fill a field.
- **Policy edits need backups and human approval.** Follow the AGENTS protocol: preserve
  pre-edit copies, record the trigger and review status in the commit message, and avoid
  weakening enforcement or deleting sources without explicit approval.
- **CI should enforce the project's stated quality bar.** Add the Consistency Guardian,
  JavaScript lint, HTML validation, accessibility, behavior tests, link checks, and
  dependency audits to CI; keep reports as artifacts and use fixable warnings as a
  backlog, not hidden failures.
- **A warning-heavy audit is still useful.** The full consistency audit now has zero
  critical findings, but warnings about missing sections, acronyms, source diversity, and
  enforcement authority remain legitimate editorial follow-up.

## Operations

- **Test the toolchain you ship.** Docker image layers, GitHub Actions versions, Python
  dependencies, and browser test binaries all need a real run. A successful image build
  is not a successful site build.
- **Keep caches local.** Browser binaries, generated sites, API files, and test reports
  belong in ignored local directories; exclude them from Docker context and commits.
- **Delete merged branches.** After merge, prune local and remote branches so the branch
  list reflects active work only.
- **Write the handoff down.** Keep the roadmap, contributing commands, taxonomy/media/
  equity docs, and these lessons close to the code so the next contributor can verify
  the system instead of guessing.
