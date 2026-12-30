---
layout: default
title: The Integrity Engine
permalink: /integrity-engine/
date: 2026-05-03
slug: integrity-engine
summary: How people, AI prompts, and open-source code work together to review policies, what is automated and what is not, and how you can check it yourself.
keywords: [integrity, transparency, ai-agents, verification, workflow]
official_sources:
  - url: "https://github.com/Open-Climate-Resilience-Policies/OCRP/blob/main/scripts/consistency_guardian.py"
    title: "Consistency Guardian — source code"
    accessed: "2026-05-03"
  - url: "https://github.com/Open-Climate-Resilience-Policies/OCRP/blob/main/AGENTS.md"
    title: "AGENTS.md — agent protocol specification"
    accessed: "2026-05-03"
---

# The Integrity Engine

<p class="ie-lead">We don't ask you to <em>trust us</em>. We show you the work. This page describes the review process we ask editors to follow, which parts are automated today, and which parts depend on people.</p>

---

## What Is Automated Today

| Check | When it runs | What it does |
| --- | --- | --- |
| Site build and search index | Every pull request and every change to the main branch | Fails if a page cannot be built |
| Link check | Every pull request and every change to the main branch | Fails if a page listed in a policy's official sources is missing. Warns if a website blocks automated visits |
| Accessibility and behavior tests | Every pull request and every change to the main branch | Tests pages in a browser with automated tools |
| Frontmatter validation | Before the site is published | Fails if a required field is missing |
| Consistency Guardian | Only when an editor runs the script | Reports on structure, language, overlap, and links |
| Agents A, B, and C | Only when an editor uses the prompts with an AI tool | Suggest corrections for a person to review |

No automated check confirms that a source supports the claim it is attached to.

---

## The Core Question: How Do We Trust It?

Three things make this library different from a random climate blog:

1. **The process is public.** The rules we give to AI tools are written in [`AGENTS.md`](https://github.com/Open-Climate-Resilience-Policies/OCRP/blob/main/AGENTS.md). Some of them are also checked by open-source Python scripts that anyone can read, run, or fork.
2. **Humans are in the loop.** AI tools flag problems; people merge changes to the main branch.
3. **We use "Verification", not "Truth".** Our goal is that each claim is either *substantiated by cited evidence* or *labelled as unverified*. We have not reached that goal for every policy yet.

---

## The Four Agents

<div class="ie-agents" role="list" aria-label="Integrity Engine agents">

  <div class="ie-agent" role="listitem">
    <div class="ie-agent-icon" aria-hidden="true">🔬</div>
    <div class="ie-agent-body">
      <h3 class="ie-agent-name">Agent A — The Scientist</h3>
      <p class="ie-agent-role"><strong>Role:</strong> Physical-reality check</p>
      <p class="ie-agent-trigger"><strong>Trigger:</strong> Any claim about emissions, health outcomes, or engineering specifications</p>
      <p>Compares factual claims with the cited evidence source. If the evidence doesn't support a claim, the review flags it as <strong>Unsubstantiated</strong> so that an editor can correct the citation or remove the claim.</p>
    </div>
  </div>

  <div class="ie-agent" role="listitem">
    <div class="ie-agent-icon" aria-hidden="true">📊</div>
    <div class="ie-agent-body">
      <h3 class="ie-agent-name">Agent B — The CFO</h3>
      <p class="ie-agent-role"><strong>Role:</strong> Economic stress test</p>
      <p class="ie-agent-trigger"><strong>Trigger:</strong> Any mandate involving procurement timelines, construction, or cost estimates</p>
      <p>Reviews supply-chain lead times and flags "Unfunded Mandates". Catches vague economic language — "strive to be cost-effective" → rejected; "shall not exceed $X per unit" → accepted. Timelines must reference a specific trigger event, not an absolute date.</p>
    </div>
  </div>

  <div class="ie-agent" role="listitem">
    <div class="ie-agent-icon" aria-hidden="true">🌡️</div>
    <div class="ie-agent-body">
      <h3 class="ie-agent-name">Agent C — The Sleep Doctor</h3>
      <p class="ie-agent-role"><strong>Role:</strong> Public-health impact analysis</p>
      <p class="ie-agent-trigger"><strong>Trigger:</strong> Any housing code, heat plan, or air-quality policy</p>
      <p>Checks that every indoor-environment policy defines a <strong>Maximum Indoor Temperature for Nighttime Recovery</strong>. Policies that affect sleep and health need quantified thresholds. A number without a unit, or without a source, should be returned for revision.</p>
    </div>
  </div>

  <div class="ie-agent" role="listitem">
    <div class="ie-agent-icon" aria-hidden="true">🛡️</div>
    <div class="ie-agent-body">
      <h3 class="ie-agent-name">Agent D — The Consistency Guardian</h3>
      <p class="ie-agent-role"><strong>Role:</strong> Structure, citations, overlap, and enforcement language</p>
      <p class="ie-agent-trigger"><strong>Trigger:</strong> An editor runs the script on new or edited policies, or on the full library</p>
      <p>Runs eight checks: frontmatter completeness, binding language, numeric threshold validity, overlap with existing policies, citation link health, geographic compatibility, readability, and an adversarial "red team" stress test. The script is open-source: <a href="https://github.com/Open-Climate-Resilience-Policies/OCRP/blob/main/scripts/consistency_guardian.py"><code>scripts/consistency_guardian.py</code></a>.</p>
    </div>
  </div>

</div>

---

## The Full Workflow

The diagram below shows the process we ask editors to follow, from first draft to published page. The agent checks in it are started by a person. They do not run automatically and do not block a pull request.

<div class="ie-workflow" role="img" aria-label="Policy workflow diagram: draft enters the pipeline, passes through four agent checks, reaches human review, then is published or returned for revision">

  <div class="ie-flow">

    <div class="ie-step ie-step--input">
      <span class="ie-step-icon" aria-hidden="true">📄</span>
      <span class="ie-step-label">Policy Draft</span>
      <span class="ie-step-sub">Markdown file in <code>_policies/</code></span>
    </div>

    <div class="ie-arrow" aria-hidden="true">↓</div>

    <div class="ie-step ie-step--trigger">
      <span class="ie-step-icon" aria-hidden="true">⚡</span>
      <span class="ie-step-label">Pull Request</span>
      <span class="ie-step-sub">GitHub PR opens; automated tests run</span>
    </div>

    <div class="ie-arrow" aria-hidden="true">↓</div>

    <div class="ie-stage" role="group" aria-label="AI agent review stage">
      <div class="ie-stage-label">AI Agent Review Chain</div>
      <div class="ie-stage-agents">

        <div class="ie-mini-agent ie-mini-agent--a">
          <span aria-hidden="true">🔬</span>
          <span>Agent A</span>
          <span class="ie-mini-sub">Science check</span>
        </div>

        <div class="ie-mini-arrow" aria-hidden="true">→</div>

        <div class="ie-mini-agent ie-mini-agent--b">
          <span aria-hidden="true">📊</span>
          <span>Agent B</span>
          <span class="ie-mini-sub">Economic test</span>
        </div>

        <div class="ie-mini-arrow" aria-hidden="true">→</div>

        <div class="ie-mini-agent ie-mini-agent--c">
          <span aria-hidden="true">🌡️</span>
          <span>Agent C</span>
          <span class="ie-mini-sub">Health audit</span>
        </div>

        <div class="ie-mini-arrow" aria-hidden="true">→</div>

        <div class="ie-mini-agent ie-mini-agent--d">
          <span aria-hidden="true">🛡️</span>
          <span>Agent D</span>
          <span class="ie-mini-sub">Consistency</span>
        </div>

      </div>
    </div>

    <div class="ie-arrow" aria-hidden="true">↓</div>

    <div class="ie-gate">
      <div class="ie-gate-inner">
        <span class="ie-gate-icon" aria-hidden="true">🚦</span>
        <div>
          <div class="ie-gate-title">Review Report Generated</div>
          <div class="ie-gate-sub">PASSED checks, WARNINGS, and CRITICAL ISSUES listed</div>
        </div>
      </div>
    </div>

    <div class="ie-branch">
      <div class="ie-branch-path ie-branch-path--fail">
        <div class="ie-branch-label" aria-label="If issues found">⚠️ Issues found</div>
        <div class="ie-step ie-step--return">
          <span class="ie-step-icon" aria-hidden="true">↩️</span>
          <span class="ie-step-label">Returned for revision</span>
          <span class="ie-step-sub">The editor makes the fixes or explains why not</span>
        </div>
      </div>

      <div class="ie-branch-divider" aria-hidden="true">or</div>

      <div class="ie-branch-path ie-branch-path--pass">
        <div class="ie-branch-label" aria-label="If all checks pass">✅ All checks pass</div>
        <div class="ie-step ie-step--human">
          <span class="ie-step-icon" aria-hidden="true">👤</span>
          <span class="ie-step-label">Human Review Required</span>
          <span class="ie-step-sub">A maintainer reads the change and decides whether to merge it</span>
        </div>
      </div>
    </div>

    <div class="ie-arrow" aria-hidden="true">↓</div>

    <div class="ie-step ie-step--backup">
      <span class="ie-step-icon" aria-hidden="true">💾</span>
      <span class="ie-step-label">Backup Created</span>
      <span class="ie-step-sub">Earlier versions stay in the Git history</span>
    </div>

    <div class="ie-arrow" aria-hidden="true">↓</div>

    <div class="ie-step ie-step--publish">
      <span class="ie-step-icon" aria-hidden="true">🌐</span>
      <span class="ie-step-label">Published</span>
      <span class="ie-step-sub">Jekyll builds the page; policy is live with full audit trail</span>
    </div>

  </div>

</div>

---

## Trust Mechanisms at Each Stage

<div class="ie-trust-grid">

  <div class="ie-trust-card">
    <h3>Open-Source Scripts</h3>
    <p>The policy checks are implemented in public Python code in the <a href="https://github.com/Open-Climate-Resilience-Policies/OCRP/tree/main/scripts"><code>scripts/</code> directory</a>. You can read it, run it locally, and open an issue if you disagree with a rule.</p>
  </div>

  <div class="ie-trust-card">
    <h3>Binding Language Checks</h3>
    <p>The Guardian script flags vague verbs such as "encourage" and "strive to", and looks for "shall", "must", and "required to". It reports the problem to the editor. It does not stop a change from being published.</p>
  </div>

  <div class="ie-trust-card">
    <h3>Citation Link Auditing</h3>
    <p>Each URL in <code>official_sources</code> is requested when a change is proposed. A missing page fails the check. An editor can run <a href="https://github.com/Open-Climate-Resilience-Policies/OCRP/blob/main/scripts/apply_wayback_replacements.py">a script that looks for an archived copy</a> in the Wayback Machine. The check cannot tell whether a page is the right source.</p>
  </div>

  <div class="ie-trust-card">
    <h3>No Autonomous Publishing</h3>
    <p>AI tools produce drafts and reports; people merge changes. This is a project rule. It is not enforced by GitHub branch protection today.</p>
  </div>

  <div class="ie-trust-card">
    <h3>Recorded Edits</h3>
    <p>Git keeps every earlier version of a policy. Our rules ask that the commit message for an AI-assisted edit records which tool made the edit and why.</p>
  </div>

  <div class="ie-trust-card">
    <h3>Public Audit Trail</h3>
    <p>Every change is a Git commit. The full history is publicly visible on GitHub. You can compare any version to any other version and see exactly what changed.</p>
  </div>

</div>

---

## What the AI Does and Does Not Do

<div class="ie-dos-donts">
  <div class="ie-does">
    <h3>✅ AI does</h3>
    <ul>
      <li>Reformat raw policy text into the standard structure</li>
      <li>Flag vague enforcement language for human correction</li>
      <li>Help editors compare claims with their sources</li>
      <li>Detect overlap with existing policies</li>
      <li>Run adversarial "red team" tests to find loopholes</li>
      <li>Generate a structured review report for human decision-making</li>
    </ul>
  </div>
  <div class="ie-does-not">
    <h3>🚫 AI is not allowed to</h3>
    <ul>
      <li>Invent citations or fabricate data</li>
      <li>Publish or merge content autonomously</li>
      <li>Weaken enforcement language without human approval</li>
      <li>Remove official source citations without human approval</li>
      <li>Change numeric thresholds or safety factors without a flagged human review</li>
      <li>Access user data or send information to third-party services</li>
    </ul>
  </div>
</div>

---

## Known Limitations

No automated system is perfect, and AI tools can break the rules above. Known failure modes include:

- A cited source may be the wrong document, or may be summarized inaccurately. The link check only tests that a page answers. In December 2026 we found citations that linked to unrelated papers, and we corrected or removed the ones we found.
- Numeric thresholds may be transcribed incorrectly from tables or mixed-format documents.
- Legal terminology may not translate correctly across jurisdictions (Common Law vs. Civil Code).
- The adversarial stress test is only as strong as the patterns it has been trained to look for.

**We treat every credible correction as a priority.** Use the button below or [open a GitHub Issue directly](https://github.com/Open-Climate-Resilience-Policies/OCRP/issues/new?labels=content-error&template=content_error.md&title=Content+error%3A+).

---

## Run It Yourself

You can run the Consistency Guardian script locally:

```bash
# 1. Set up
python3 -m venv venv && source venv/bin/activate
pip install -r scripts/requirements.txt

# 2. Check all policies
python scripts/consistency_guardian.py --all

# 3. Check only policies you've changed
python scripts/consistency_guardian.py --changed

# 4. Auto-archive any dead links
python scripts/consistency_guardian.py --update-redirects --all
```

Source: [`scripts/consistency_guardian.py`](https://github.com/Open-Climate-Resilience-Policies/OCRP/blob/main/scripts/consistency_guardian.py)

---

*Last verified: 2026-12-30 · <a href="{{ '/about/#quality-assurance' | relative_url }}">Back to About →</a>*

<style>
/* ─── Integrity Engine page styles ─────────────────────────────────────── */

/* Component-level custom properties — allows dark-mode overrides without
   hardcoding hex values in every rule */
.ie-workflow,
.ie-dos-donts {
  --ie-error:     #c0392b;
  --ie-error-bg:  #fde8e8;
  --ie-pass:      var(--color-accent);
  --ie-pass-bg:   #e8f8ec;
}

/* Per-agent accent colors (intentional visual differentiation) */
.ie-agent-a-accent { --ie-agent-color: #2980b9; }
.ie-agent-b-accent { --ie-agent-color: #8e44ad; }
.ie-agent-c-accent { --ie-agent-color: #e67e22; }

/* Dark-mode overrides for component variables */
@media (prefers-color-scheme: dark) {
  .ie-workflow,
  .ie-dos-donts {
    --ie-error:    #f08080;
    --ie-error-bg: #3d1515;
    --ie-pass:     var(--color-accent);
    --ie-pass-bg:  #0d2e14;
  }
}

:root[data-theme="dark"] .ie-workflow,
:root[data-theme="dark"] .ie-dos-donts {
  --ie-error:    #f08080;
  --ie-error-bg: #3d1515;
  --ie-pass:     var(--color-accent);
  --ie-pass-bg:  #0d2e14;
}

.ie-lead {
  font-size: 1.2rem;
  color: var(--color-text-light);
  line-height: 1.7;
  margin-bottom: var(--spacing-lg);
}

/* Four-agent cards */
.ie-agents {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: var(--spacing-md);
  margin: var(--spacing-lg) 0;
}

.ie-agent {
  display: flex;
  gap: var(--spacing-sm);
  background: var(--color-bg-secondary);
  border: 1px solid var(--color-border);
  border-radius: 8px;
  padding: var(--spacing-md);
}

.ie-agent-icon {
  font-size: 2rem;
  line-height: 1;
  flex-shrink: 0;
}

.ie-agent-name {
  margin: 0 0 0.25rem;
  font-size: 1.1rem;
  color: var(--color-primary);
}

.ie-agent-role,
.ie-agent-trigger {
  margin: 0.15rem 0;
  font-size: 0.9rem;
  color: var(--color-text-light);
}

.ie-agent-body p:last-child {
  margin-bottom: 0;
}

/* Workflow diagram */
.ie-workflow {
  background: var(--color-bg-secondary);
  border: 1px solid var(--color-border);
  border-radius: 12px;
  padding: var(--spacing-lg);
  margin: var(--spacing-lg) 0;
  overflow-x: auto;
}

.ie-flow {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.5rem;
  min-width: 300px;
}

.ie-step {
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  padding: var(--spacing-sm) var(--spacing-md);
  border-radius: 8px;
  border: 2px solid var(--color-border);
  background: var(--color-bg);
  width: 100%;
  max-width: 480px;
  gap: 0.2rem;
}

.ie-step-icon {
  font-size: 1.5rem;
}

.ie-step-label {
  font-weight: 600;
  font-size: 1rem;
  color: var(--color-text);
}

.ie-step-sub {
  font-size: 0.85rem;
  color: var(--color-text-light);
}

.ie-step--input  { border-color: var(--color-primary-light); }
.ie-step--trigger { border-color: var(--color-primary); }
.ie-step--return { border-color: var(--ie-error); max-width: 280px; }
.ie-step--human  { border-color: var(--color-accent); max-width: 280px; }
.ie-step--backup { border-color: var(--color-primary-light); }
.ie-step--publish { border-color: var(--color-accent); background: color-mix(in srgb, var(--color-accent) 8%, var(--color-bg)); }

.ie-arrow {
  font-size: 1.5rem;
  color: var(--color-text-muted);
  line-height: 1;
  padding: 0.1rem 0;
}

/* Agent stage */
.ie-stage {
  width: 100%;
  max-width: 640px;
  border: 2px solid var(--color-primary);
  border-radius: 8px;
  padding: var(--spacing-sm);
  background: var(--color-bg);
}

.ie-stage-label {
  font-weight: 600;
  font-size: 0.85rem;
  color: var(--color-primary);
  text-align: center;
  margin-bottom: 0.5rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.ie-stage-agents {
  display: flex;
  align-items: center;
  justify-content: center;
  flex-wrap: wrap;
  gap: 0.25rem;
}

.ie-mini-agent {
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  padding: 0.5rem 0.75rem;
  border-radius: 6px;
  border: 1px solid var(--color-border);
  background: var(--color-bg-secondary);
  font-size: 0.85rem;
  font-weight: 600;
  gap: 0.1rem;
  min-width: 72px;
}

.ie-mini-sub {
  font-weight: 400;
  font-size: 0.75rem;
  color: var(--color-text-light);
}

.ie-mini-agent--a { border-color: #2980b9; }
.ie-mini-agent--b { border-color: #8e44ad; }
.ie-mini-agent--c { border-color: #e67e22; }
.ie-mini-agent--d { border-color: var(--color-accent); }

.ie-mini-arrow {
  font-size: 1.1rem;
  color: var(--color-text-muted);
}

/* Gate */
.ie-gate {
  width: 100%;
  max-width: 480px;
  border: 2px solid var(--color-warning-border);
  background: var(--color-warning-bg);
  border-radius: 8px;
  padding: var(--spacing-sm) var(--spacing-md);
}

.ie-gate-inner {
  display: flex;
  align-items: flex-start;
  gap: var(--spacing-sm);
}

.ie-gate-icon {
  font-size: 1.5rem;
  flex-shrink: 0;
}

.ie-gate-title {
  font-weight: 600;
  color: var(--color-text);
}

.ie-gate-sub {
  font-size: 0.85rem;
  color: var(--color-text-light);
  margin-top: 0.15rem;
}

/* Branch */
.ie-branch {
  display: flex;
  align-items: flex-start;
  justify-content: center;
  gap: var(--spacing-md);
  width: 100%;
  max-width: 640px;
  flex-wrap: wrap;
}

.ie-branch-path {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.5rem;
  flex: 1;
  min-width: 220px;
}

.ie-branch-label {
  font-size: 0.9rem;
  font-weight: 600;
  padding: 0.25rem 0.75rem;
  border-radius: 4px;
  text-align: center;
}

.ie-branch-path--fail .ie-branch-label  { background: var(--ie-error-bg); color: var(--ie-error); }
.ie-branch-path--pass .ie-branch-label  { background: var(--ie-pass-bg); color: var(--ie-pass); }

.ie-branch-divider {
  font-size: 0.9rem;
  color: var(--color-text-muted);
  font-style: italic;
  align-self: center;
  padding: 0 0.5rem;
}

/* Trust grid */
.ie-trust-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: var(--spacing-md);
  margin: var(--spacing-lg) 0;
}

.ie-trust-card {
  background: var(--color-bg-secondary);
  border: 1px solid var(--color-border);
  border-left: 4px solid var(--color-accent);
  border-radius: 4px;
  padding: var(--spacing-md);
}

.ie-trust-card h3 {
  margin-top: 0;
  font-size: 1rem;
  color: var(--color-primary);
}

.ie-trust-card p {
  margin: 0;
  font-size: 0.95rem;
}

/* Dos and don'ts */
.ie-dos-donts {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--spacing-md);
  margin: var(--spacing-lg) 0;
}

.ie-does,
.ie-does-not {
  background: var(--color-bg-secondary);
  border: 1px solid var(--color-border);
  border-radius: 8px;
  padding: var(--spacing-md);
}

.ie-does h3 {
  margin-top: 0;
  color: var(--color-accent);
}

.ie-does-not h3 {
  margin-top: 0;
  color: var(--ie-error);
}

.ie-does ul,
.ie-does-not ul {
  padding-left: 1.25rem;
  margin: 0;
}

.ie-does li,
.ie-does-not li {
  margin-bottom: 0.4rem;
  font-size: 0.95rem;
}

/* Mobile responsiveness */
@media (max-width: 600px) {
  .ie-dos-donts {
    grid-template-columns: 1fr;
  }

  .ie-stage-agents {
    flex-direction: column;
    align-items: stretch;
  }

  .ie-mini-arrow {
    transform: rotate(90deg);
    align-self: center;
  }
}
</style>
