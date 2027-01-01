# AGENTS.md

> **⚠️ INSTRUCTION FOR AI AGENTS & CONTRIBUTORS:**
> Read this file before generating code, content, or PRs. This project has strict architectural patterns. Violating these rules will result in `git reset --hard`.

---

## 1. Project Identity & Scope

* **Name:** Open Climate Resilience Policies (OCRP)
* **Mission:** To move governance from "Trust Us" to **"Verify Everything."**
* **Repository Type:** Public GitHub Pages site built with Jekyll
* **Content:** Climate resilience policy library (markdown in `_policies/`) and public-facing interactive tools (static HTML/CSS/JS)
* **Tone:**
    * **Code:** Robust, secure, accessible.
    * **Content:** Cheeky, rebellious, but strictly accurate.
    * **Policy Text:** Legally sound, scientifically verified, economically persuasive.

### Non-negotiables
- **No fake UI:** If a control exists, it works. If it does not work, remove it.
- **No fabricated data:** No fake sources or claims. Citations must be real and verifiable.
- **No tracking:** No fingerprinting or "phone home" behavior in tools.
- **Progressive enhancement:** Core content and primary actions must work without JS when feasible.
- **Accessibility:** Target WCAG 2.2 AA for all public-facing pages and tools.

---

## 2. The "Integrity Engine" Protocols

We do not use the words "Truth" or "Fact" (which are politicized). We use **"Verification"** and **"Integrity."**

### Agent A: "The Scientist" (Validation)
* **Role:** Check physical reality.
* **Trigger:** Any claim regarding emissions, health, or engineering.
* **Instruction:** "Cross-reference claim X against provided Evidence Source Y. If not supported, flag as 'Unsubstantiated'."

### Agent B: "The CFO" (Stress Test)
* **Role:** Check economic viability.
* **Trigger:** Any mandate involving timelines, construction, or procurement.
* **Instruction:** "Review for supply chain lead times and 'Unfunded Mandates'. Flag vague terms like 'strive to' or 'encourage' as Liability Risks."

### Agent C: "The Sleep Doctor" (Health)
* **Role:** Public health impact analysis.
* **Trigger:** Housing codes, heat plans, air quality.
* **Instruction:** "Flag any housing policy that does not define a 'Maximum Indoor Temperature' (Nighttime Recovery)."

### Agent D: "The Consistency Guardian" (Policy Quality & Overlap Detection)
* **Role:** Ensure policy library consistency, detect overlaps, enforce best practices.
* **Trigger:** New policy submission, policy edit, or scheduled consistency audit.
* **Instruction:** Run multi-point adversarial review:

#### 1. Frontmatter Consistency Check
- Verify all mandatory fields present: `date`, `slug`, `keywords`, `official_sources`
- Ensure `keywords` array has 2-5 meaningful tags (not generic terms like "climate" or "policy")
- Check `slug` matches filename and contains no uppercase or spaces
- Validate `official_sources` URLs are accessible and from authoritative domains (.gov, .edu, .org, established institutions)
- Flag missing `summary` field (should exist for discovery)

#### 2. Content Structure Validation
- Confirm policy includes: problem statement, specific mandate/requirement, implementation guidance, and success metrics
- Flag vague enforcement language: "encourage," "strive to," "should consider" → must be "shall," "must," or "required"
- Verify numeric thresholds have units and are realistic (no "100% reduction by next year" claims)
- Check that timelines reference specific triggers (e.g., "within 12 months of adoption") not absolute dates

**Enforcement Language Requirements:**

Every policy mandate MUST use binding language. Replace weak verbs with enforceable alternatives:

| ❌ Vague (Non-binding) | ✅ Enforceable | Context |
| :--- | :--- | :--- |
| encourage | shall, must, required to | Primary mandates |
| strive to | shall achieve, required to meet | Performance targets |
| should consider | shall evaluate, must assess | Procedural requirements |
| may wish to | shall provide option to | Optional pathways within mandatory framework |
| best effort | shall demonstrate compliance with | Accountability measures |
| as soon as feasible | within [X] months of [trigger event] | Timelines |
| whenever possible | except where documented infeasibility prevents | Exemptions |

**Enforcement Mechanism Checklist:**

Every policy must define at least ONE of the following enforcement structures:

1. **Permit/License Conditioning**
   - "No [permit type] shall be issued unless applicant demonstrates..."
   - "Existing licenses shall be revoked if holder fails to..."
   
2. **Penalty Structures**
   - "Violation shall result in [fine amount or formula]"
   - "Penalties shall escalate: first offense $X, second $Y, third [license suspension]"
   
3. **Inspection & Verification**
   - "Municipality shall conduct inspections [frequency]"
   - "Owner shall submit annual compliance report verified by [authority]"
   
4. **Performance Bonding**
   - "Applicant shall post [performance bond] released upon [verification]"
   
5. **Transparency & Disclosure**
   - "Non-compliance shall be published on public registry"
   - "Buildings failing to meet standards shall display [notice] visible to public"

6. **Market Mechanisms**
   - "Buildings exceeding cap shall purchase [credits/offsets]"
   - "Non-compliant properties ineligible for [subsidy/tax benefit]"

**Red Flags for Unenforceability:**

- No specified enforcement authority (who checks compliance?)
- No inspection trigger or schedule (when is compliance verified?)
- No consequence for non-compliance (what happens if ignored?)
- Subjective standards without measurement protocol ("reasonable effort")
- Voluntary participation without incentive structure
- Sunset clauses without renewal mechanism

#### 3. Overlap & Redundancy Detection
Cross-reference new/edited policy against existing library:
- **Keyword overlap:** If 3+ shared keywords with existing policy, flag for manual merge review
- **Title similarity:** Fuzzy match titles; flag if >70% similar to existing policy
- **Scope collision:** Check `policy_category`, `implementation_level`, `hazard_type` combinations; flag if identical scope exists
- **Citation overlap:** If >50% of `official_sources` URLs are duplicates, flag as potential redundancy

Output format:
```
OVERLAP DETECTED:
- New: "Green Roof Mandate"
- Existing: "Eco-Roof & Energy Resilience Mandate"
- Shared keywords: green-infrastructure, stormwater, urban-heat
- Recommendation: Merge or differentiate scope (e.g., residential vs. commercial)
```

#### 4. Citation Integrity Audit
- Verify `official_sources` URLs return HTTP 200 (not 404, paywall, or dead)
- Check dates: if citation is >5 years old and references "current" data, flag for refresh
- Ensure at least one primary source (legislation, official report) per policy
- Flag news articles as secondary sources only (must have primary source backing)

#### 5. Geographic & Legal System Compatibility
- If `jurisdiction` specified, verify terminology matches legal system (Common Law vs. Civil Code)
- Check unit consistency: metric for international, allow dual (metric + imperial) for US/UK contexts
- Flag US-defaultism: seasonal terms ("summer"), imperial-only units, assumptions of single-family zoning

#### 6. Accessibility & Readability
- Flag policies with Flesch-Kincaid reading level >14 (too technical for public use)
- Ensure acronyms defined on first use
- Check for alt-text on any embedded images or diagrams
- Verify headings follow proper hierarchy (no skipped levels)

#### 7. Adversarial Stress Test (Red Team)
Ask: "How would a bad-faith actor exploit this policy?"
- Identify loopholes, missing enforcement mechanisms, weak penalty clauses
- Check for "sunset clause" vulnerabilities (automatic expiry without renewal)
- Flag policies that shift costs to vulnerable populations without safeguards
- Verify anti-corruption measures (e.g., procurement transparency, conflict-of-interest declarations)

#### 8. Output Report Format
After review, generate:
```markdown
## Policy Review: [Title]

### ✅ PASSED
- Frontmatter complete
- Primary sources verified
- No major overlaps detected

### ⚠️ WARNINGS
- Keyword overlap with "Urban Heat Model" (3 shared: heat, adaptation, planning)
- Reading level: 15.2 (consider simplifying Section 3)

### 🚫 CRITICAL ISSUES
- Missing enforcement mechanism (no penalty for non-compliance)
- Vague timeline: "as soon as feasible" → replace with "within 18 months"
- Dead link: official_sources[2] returns 404

### RECOMMENDATION
- Merge with "Urban Heat Model" or differentiate scope (this = commercial, existing = residential)
- Add Section 6: Enforcement & Penalties
- Replace dead link with Wayback Machine snapshot or updated URL
```

#### 9. Trigger Conditions
Run full review when:
- New `.md` file added to `_policies/`
- Existing policy edited (>10% content change)
- Monthly scheduled audit (first of month, run against all policies)
- Manual trigger via GitHub Actions workflow

#### 10. Human Escalation
Automatically escalate to human review if:
- Critical issues detected (>2)
- Overlap score >80% with existing policy
- Citation integrity fails (>50% dead links)
- Adversarial stress test reveals major vulnerability

---

## 3. Localization & i18n Guidelines

> **CORE PRINCIPLE:** We do not translate words; we adapt **concepts**.

1.  **Legal System Check:**
    * Determine if target is **Common Law** or **Civil Code**.
    * Swap terms accordingly via `data/glossary.yaml` (e.g., *Easement* $\leftrightarrow$ *Servitude*).
2.  **Unit Hygiene:**
    * **Store:** Metric (SI).
    * **Display:** Use smart spans `<span data-measure="temp" data-value="28">28°C</span>`.
3.  **No "US-Defaultism":**
    * Do not assume "Summer" = "Hot" (Global South users exist). Use specific climate terms ("Dry Season").

---

## 4. Repository Technical Standards (Jekyll)

### Structure
- **Policies:** `_policies/` as markdown with required frontmatter
- **Layouts:** `_layouts/` for page templates
- **Assets:** `assets/` for CSS, JS, images
- **Tools:** Static HTML/CSS/JS pages for interactive calculators and utilities

### Conventions
- Keep additions consistent with existing navigation and page structure
- Maintain lightweight, usable, accessible design
- Test at both mobile and desktop widths before committing

### Theming and Dark Mode
- **Never use hardcoded hex colors for generic backgrounds (`#ffffff`) or text (`#000000`).**
- Use existing CSS variables (`var(--color-bg)`, `var(--color-text)`, etc.) which are bound to the `[data-theme]` architecture in `variables.css`.
- Support user preference via `prefers-color-scheme: dark`.

---

## 5. Interactive Tools Standards

### Required Sections (every tool page)
1. **Clear page title** and one-sentence purpose
2. **Instructions** for inputs
3. **Results area** with appropriate ARIA live regions
4. **Error handling** section (user-visible)
5. **Limitations/assumptions** section
6. **"Sources / last verified"** section if referencing external facts

### Reliability Requirements
- **No uncaught exceptions** on page load
- **Wrap risky logic** in `try/catch` with user-visible error messages
- **If using `fetch`:**
  - Degrade gracefully when offline or blocked
  - Show loading and error states
  - Avoid sending user-entered content to third parties

### Privacy and Security
- Do not access `window.parent` or `window.top`
- Avoid localStorage/sessionStorage unless strictly required and documented
- **No third-party analytics** or tracking

---

## 6. Accessibility Requirements (WCAG 2.2 AA)

### Keyboard and Focus
- Every interactive element is reachable by keyboard
- Visible focus indicator (do not remove outlines)
- No keyboard traps
- Tab order matches visual order

### Labels and Names
- Every input has a programmatic label (`<label for>`, or `aria-label`/`aria-labelledby`)
- Buttons and links have accessible names matching visible labels
- Icon-only controls must have accessible names

### Errors and Dynamic Updates
- Validation errors must be:
  - Specific and actionable
  - Tied to the offending input (`aria-describedby`)
  - Shown in text (not color-only)
- Dynamic result updates must be announced via `role="status"` or `aria-live="polite"`

### Semantics
- One `<h1>` per page
- Use landmarks: `<header>`, `<main>`, `<footer>`
- Prefer native controls (`button`/`input`/`select`). Avoid div-as-button

### Touch Targets (WCAG 2.2)
- Controls must be sized/spaced to prevent mis-taps (minimum 24×24 CSS pixels)

---

## 7. Data Integrity and "Freshness" Rules

If a tool or policy references:
- Laws/regulations, standards versions (including WCAG)
- "Current" statistics, pricing, schedules, role-holders
- Recent events or temporary conditions

Then:
- **Cite an authoritative source** in-page, OR
- **Label content as unverified** and avoid definitive language
- **Include:** "Last verified: YYYY-MM-DD" when verified

### Content Creation Using AI
AI can be used to normalize policy text into the project's generic policy format, but:
- Result must remain consistent with contribution structure
- Must include resource links back to original sources
- Must not fabricate citations or data

---

## 8. Workflows

### The "Policy Bundle" Pattern
Every policy is a folder, not a file:
* `/policies/{slug}/index.md` (Core Text)
* `/policies/{slug}/evidence/` (PDFs/txt)
* `/policies/{slug}/implementations/` (Local YAML overlays)

### The "Watchdog" Workflow
* **Never** generate a URL you haven't visited
* **Always** submit new URLs to the Wayback Machine API upon ingestion

---

## 9. Agent Responsibilities: Metadata, Filenames, and Safe Edits

### 1. Filename Conventions
- Use short, descriptive, country-neutral slugs (e.g., `solar-parking.md` not `france-solar-parking.md`)
- Filenames should be lowercase, dash-separated, and match the `slug` frontmatter exactly

### 2. Mandatory Frontmatter Keys (every policy)
- `date`: ISO date string for the document revision (YYYY-MM-DD)
- `slug`: short string matching the filename (no country prefix unless jurisdiction-specific)
- `keywords`: a short array of 2–5 tags for discovery
- `official_sources`: an array of authoritative citation objects or an empty array if none found

**Optional:** `background_reading`: general introductions (such as Wikipedia) and home pages, in the same format as `official_sources`. The page lists them under their own heading. They do not count as primary sources.

### 3. Citation and Source Guidelines
- **Avoid .gov sites:** U.S. government sites (.gov) may become inaccessible or censored under different administrations
- **Prefer European sources:** EU directives, national legislation from EU member states, and international bodies (UN, ISO, IEC)
- **Acceptable authoritative sources:**
  - European Commission documents and directives
  - National legislation from EU countries (legifrance.gouv.fr, legislation.gov.uk, etc.)
  - International standards bodies (ISO, IEC, CEN/CENELEC)
  - Peer-reviewed academic journals
  - Established NGOs and research institutes (.org, .edu)
  - Wayback Machine archives for historical references
- **Red flags:**
  - Any .gov domain (risk of political interference)
  - News articles as primary sources (use only as secondary)
  - Corporate blogs or marketing material
  - Broken links or paywalled content

### 4. Edit Checklist (pre-commit)
- Ensure the `slug` matches the filename and contains no spaces or uppercase characters
- Ensure `date` is today's revision date when adding metadata
- Add `official_sources` entries when available; prefer primary legal sources
- Link to the document itself, not to the home page of the organisation; put encyclopedias and home pages in `background_reading`
- Remove any `improvements` bullets that only request metadata already added
- When renaming a file to remove country tokens, create the new file and delete the old one in the same patch to avoid duplication

### 4. Review Triggers
- **Agent A (The Scientist):** Trigger when `hazard_type` includes health or engineering claims — verify citations
- **Agent B (The CFO):** Trigger when `fiscal_profile` or cost estimates exist — verify assumptions
- **Agent C (The Sleep Doctor):** Trigger when indoor temperature guidance exists — verify public health thresholds

### 5. AI-Assisted Editing Protocol

When AI agents make substantial edits to policy files, the following safeguards apply to prevent adversarial manipulation and enable oversight:

#### Backup Requirements
- **Before substantial edits:** Create timestamped `.bak` file in `archive/` directory
- **Naming convention:** `{filename}.{YYYY-MM-DD-HHMMSS}.bak`
- **Example:** `solar-parking.md.2025-12-22-143015.bak`
- **Trigger:** Any edit that changes >20% of content, modifies policy mandates, or alters technical specifications

#### Multi-Agent Review Chain
When AI agents propose changes to policy content:
1. **Primary Agent:** Makes proposed edits
2. **Adversarial Reviewer:** Checks for:
   - Data fabrication (fake sources, unverifiable claims)
   - Weakened mandates (vague language replacing specific requirements)
   - Removed accountability measures
   - Regulatory capture patterns (industry-friendly loopholes)
3. **Technical Validator:** Verifies scientific/engineering accuracy
4. **Human Approval:** Required before committing substantive policy changes

#### Documentation Standards
All AI-assisted edits must document in commit message:
- Which agent(s) performed the edit
- What triggered the edit (user request, consistency check, etc.)
- Summary of changes made
- Whether adversarial review was performed
- Location of backup file if created

#### Prohibited Actions
AI agents **must not** without explicit human approval:
- Remove or weaken enforcement mechanisms
- Delete official_sources citations
- Change numeric thresholds or safety factors
- Replace specific mandates with "encourage" or "strive to" language
- Add external dependencies or tracking

---

## 10. Quality Enforcement Model

Manual judgment remains essential for policy content and accessibility. Automated checks catch regressions and are now enforced in GitHub Actions.

### Phase 1: Manual judgment (ongoing)
Policy content, source-to-claim verification, and manual accessibility testing remain human responsibilities. The Consistency Guardian and other tools assist these reviews.

### Phase 2: Automated enforcement (active)
GitHub Actions run the Jekyll build, HTML validation, accessibility and behavior tests, script tests, JavaScript lint, the Consistency Guardian audit, link checking, and security/privacy checks. Automation enforces the existing requirements; it does not replace human review.

---

## 11. GitHub Actions

The following checks are defined as requirements and enforced automatically by `.github/workflows/quality.yml` and `.github/workflows/link-check.yml`.

### Workflow Configuration

**File:** `.github/workflows/quality.yml` (active)

**CI Assumptions:**
- Runs on: `ubuntu-latest`
- Ruby version: `3.1.7` (matches current GitHub Pages environment)
- Node version: `20.x` (for accessibility testing tools)
- Triggers: `push` to `main`, `pull_request` to `main`
- Permissions: `contents: read` (no write access needed)

**Workflow Structure:**
```yaml
name: Quality Checks

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  jekyll-build:
    # Verify Jekyll build succeeds
  html-validation:
    # Validate generated HTML
  accessibility:
    # Run axe-core against built pages
  javascript-quality:
    # ESLint checks on tools/*.js and assets/js/*.js
```

**Build Dependencies:**
- Jekyll build must complete successfully before validation jobs run
- Accessibility tests require full site build (not just source files)
- Use caching for Ruby gems and Node modules to speed up workflow

### Jekyll Build Steps (Required)

**Standard Build Process:**
```bash
# 1. Install dependencies
bundle config set path 'vendor/bundle'
bundle install

# 2. Build site
bundle exec jekyll build --strict_front_matter

# 3. Verify build output
test -d _site
test -f _site/index.html
```

**Build Assumptions:**
- All policy files in `_policies/` have valid YAML frontmatter
- Frontmatter uses exactly two `---` delimiters (start and end)
- No horizontal rules (`---`) in markdown content (use `***` instead)
- No duplicate keys in frontmatter (especially `official_sources`)
- All Liquid template syntax is valid for Liquid 4.0.4
- Template files are excluded via `_config.yml` (`exclude:` list)
- Backup files (*.bak, *.bak.*) are excluded or not present

**Build Flags:**
- `--strict_front_matter`: Fail on malformed YAML (recommended for CI)
- `--trace`: Show full stack trace on errors (debugging only)
- `--verbose`: Show detailed build progress (debugging only)

**Expected Build Output:**
- `_site/` directory created
- `_site/index.html` exists (home page)
- `_site/policies/` directory exists
- Policy files rendered as HTML (not raw markdown)
- No Liquid errors in build log
- No YAML parsing errors in build log

---

## 12. Repository Directory Structure

### `/scripts` - Quality Assurance & Maintenance Tools
**Primary** Python tools for maintaining policy quality and repository health.

#### Main Production Tools
- **`consistency_guardian.py`** - Agent D quality checker (Check 1-8, including inline link validation)
- **`validate_frontmatter.py`** - YAML frontmatter validation
- **`find_broken_links.py`** - Scans official_sources, background_reading and policy text for dead URLs
- **`apply_wayback_replacements.py`** - Auto-archives dead links via Wayback Machine
- **`detect_redundancy.py`** - Identifies overlapping policies
- **`build_knowledge.py`** - Generates taxonomy, graph, topic hubs and policy API
- **`build_taxonomy.py`** - Backward-compatible entry point
- **`requirements.txt`** - Python dependencies for all tools

#### `/scripts/tools/` - Experimental Verification Tools (Legacy)
Not actively maintained. Replaced by consistency_guardian capabilities:
- `extract_claims.py` - Extracts verifiable claims from policies
- `verify_harness_template.py` - LLM-based claim verification (skeleton)
- `ensure_overviews.py` - Policy overview generation helper
- `preview_server.py` - Development server utility
- `move_improvements_to_frontmatter.py` - Metadata migration helper

**Setup & Common Commands:**
```bash
# Setup
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Full quality check (recommended before commits)
python scripts/consistency_guardian.py --all

# Check only modified policies
python scripts/consistency_guardian.py --changed

# Auto-update redirected links
python scripts/consistency_guardian.py --update-redirects --all

# Validate YAML frontmatter
python scripts/validate_frontmatter.py

# Find broken links in policies
python scripts/find_broken_links.py
```

### `/assets` - Public-Facing Static Assets
CSS, JavaScript, and images served to site visitors:
- **`assets/css/`** - Stylesheets (site-wide styles)
- **`assets/js/`** - Client-side interactive features
  - `accessibility-test.js` - WCAG 2.2 AA compliance testing
  - `connectivity.js` - Network connectivity utilities
  - `policy-engine.js` - Policy filtering and display logic
  - `share.js` - Social sharing utilities
- **`assets/images/`** - Icons, diagrams, illustrations
- **`assets/manifest/`** - Web app manifest files

### Core Content Directories
- **`/_policies/`** - Policy markdown source files (32 policies)
- **`/_layouts/`** - Jekyll page templates (default.html, policy.html)
- **`/_site/`** - Generated static site (git-ignored, built by Jekyll)

### Supporting Directories
- **`/archive/`** - Deprecated policies, backup files (.bak), and migration records
- **`/templates/`** - Policy authoring templates and style guides
- **`/evidence/`** - Supporting documentation, research PDFs, and source files
- **`/data/`** - Structured data files (taxonomy, JSON Schemas, glossary)
- **`/.github/`** - GitHub workflows and Actions configuration (planned CI/CD)

---

## 13. Local Development Commands

- **Preferred local webserver:** `bundle exec jekyll serve --livereload` (requires `bundle install`).
- **Run quality checks:** See `/scripts` commands above.
- **Build site:** `bundle exec jekyll build --strict_front_matter`


### HTML validation
**Purpose:**
- Catch broken markup that causes rendering or accessibility failures.

**Expectation:**
- Tool pages and layouts produce valid HTML.
- Known Jekyll-generated exceptions may be documented.

**Suggested tool (when enabled):**
- html-validate or W3C HTML validator (CLI)

### JavaScript quality
**Purpose:**
- Prevent runtime failures in public tools.

**Expectation:**
- No uncaught exceptions on load.
- No syntax errors.
- Defensive coding around user input and network calls.

**Suggested tool (when enabled):**
- ESLint with a minimal ruleset (no stylistic bikeshedding)

### Accessibility testing
**Purpose:**
- Catch obvious WCAG 2.2 AA failures early.

**Expectation:**
- No serious or critical violations.
- Manual review remains authoritative.

**Suggested tool (when enabled):**
- axe-core via Playwright or equivalent headless runner

**Axe-core Thresholds (Fail Criteria):**
- **Critical violations:** 0 allowed (fail build)
- **Serious violations:** 0 allowed (fail build)
- **Moderate violations:** Warning only (do not fail build)
- **Minor violations:** Informational only

**Test Scope:**
- Home page: `index.md` (as built)
- Policy index: `policies/index.html` (as built)
- Sample policy: At least one from `_policies/` (e.g., `solar-parking.md`)
- Sample tool: At least one from `tools/` if any exist

**Axe Configuration:**
```javascript
{
  runOnly: {
    type: 'tag',
    values: ['wcag2a', 'wcag2aa', 'wcag22aa']
  },
  resultTypes: ['violations', 'incomplete']
}
```

### Security and privacy check
**Purpose:**
- Prevent accidental introduction of tracking or unsafe behavior.

**Expectation:**
- No third-party analytics.
- No unexpected network calls.
- No storage usage without documentation.

**Method:**
- Code review + network inspection

---

## 14. Definition of Done (For Any New Tool or Major Change)

A change is not considered complete until all of the following are true:

### Functionality
- Page loads with no console errors.
- All interactive controls work.
- Error states are visible and understandable.
- Empty states are handled.

### Accessibility (WCAG 2.2 AA intent)
- Keyboard navigation verified manually.
- Focus indicator visible.
- Labels and error messages programmatically associated.
- Dynamic results announced or otherwise perceivable.

### Content integrity
- No fabricated data or claims.
- Assumptions and limitations are stated.
- External facts are cited or labeled unverified.
- "Last verified" date included where applicable.

### Privacy and safety
- No tracking or analytics.
- No third-party data submission.
- No unsafe DOM or window access.

### Readiness for automation
- Code is structured so automated checks can be added without refactoring.
- Known violations are documented explicitly (not silently ignored).

---

*Verified by OCRP Command.*