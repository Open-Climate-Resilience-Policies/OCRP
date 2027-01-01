# OCRP TODOs

_Generated 2025-12-21 · Converted to Markdown 2025-12-28 · Checked against the repository 2026-12-30_

1. **Remove vendored gems** — **completed**
   - `vendor/bundle` removed from Git index; `.gitignore` updated and committed.

2. **Push current branch** — **completed**
   - `main` pushed to `origin` (b7c21b0..92cdaef); branch now tracks `origin/main`.

3. **Inspect policies folder** — **completed**
   - List files in `_policies/` and locate duplicate/backup files that surface as empty listings on the site.

4. **Open offending files** — **completed**
   - Targets: `_policies/urban-heat-model.md.bak`, `_policies/virtual-power-plant/` (dir), `_policies/virtual-power-plant.md`, `_policies/virtual-power-plant.md.bak`, `_policies/virtual-power-plant.md.bak.overview`, etc.

5. **Fix or remove backups** — **completed**
   - Either add `published: false` to backup files' frontmatter or delete/rename them so Jekyll ignores them.
   - No backup files or empty folders are left in `_policies/`, and `_config.yml` excludes `*.bak` files.

6. **Commit and push fix** — **completed**
   - `git add ...`, `git commit -m "Fix policy backups/published flags"`, `git push`.

7. **Verify GitHub Pages build/logs** — **completed**
   - After pushing, confirm Pages/Actions builds finish without errors.
   - The last deployment of `main` (2026-05-17) succeeded.

8. **Run Docker Jekyll build (optional)** — **completed**
   - `make build-docker` now builds and validates the complete site inside the container, including the knowledge build, strict frontmatter, policy pages, and API output. The Dockerfile uses `bundle exec` and installs PyYAML in the image.

9. **Update taxonomy data for Jekyll** — **completed**
   - Taxonomy now lives in `data/taxonomy.yaml` and feeds `_data/knowledge.json`, the policy API, and generated topic hubs via `scripts/build_knowledge.py`.

10. **Add optional policy media include** — **completed**
    - Added a `media` array schema, shared `_includes/policy-media.html` include, required explicit alt-text validation, styles, API output, and [POLICY_MEDIA.md](POLICY_MEDIA.md).

11. **Standardize metadata vocabulary** — **completed**
   - Every policy now has a canonical `taxonomy:` block with stable facet IDs. Legacy fields remain deprecated for compatibility; see `TAXONOMY.md`.

12. **Embed equity & cost sections** — **completed**
   - Added standardized equity_mechanism, cost_considerations, and fiscal_profile display through `_includes/policy-equity-cost.html`; added metadata to the 15-minute city and balcony solar examples; documented the pattern in [EQUITY_AND_COST.md](EQUITY_AND_COST.md). All policies retain taxonomy affordability/equity tags and topic hubs.

13. **Implement Quality GitHub Actions workflow** — **completed**
   - Build `.github/workflows/quality.yml` with the planned Jekyll build, HTML validation, accessibility (axe), and JavaScript lint jobs so manual checks become automated.
   - All jobs, including JavaScript linting, run on every pull request. The Policy Consistency Audit runs the full Consistency Guardian suite on every pull request and uploads its report as an artifact.

14. **Automate link checker runs** — **completed**
   - Wire `scripts/find_broken_links.py` into CI or a scheduled job to catch dead/redirected citations regularly, using the redirect-rewrite flag we recently added.
   - `.github/workflows/link-check.yml` runs on pull requests, pushes to `main`, and weekly on Mondays at 09:00 UTC. It also runs the knowledge build before Jekyll so the schedule validates the current site build path.

_Roadmap complete. See [LESSONS_LEARNED.md](LESSONS_LEARNED.md) for wrap-up lessons._
