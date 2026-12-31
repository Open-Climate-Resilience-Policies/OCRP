---
layout: default
title: About
summary: Who runs Open Climate Resilience Policies, how the policy library is compiled, and what is checked by people, by AI tools, and by scripts.
permalink: /about/
date: 2025-12-21
slug: about
keywords: [about, mission, team]
official_sources:
  - url: "https://op.europa.eu/"
    title: "EU Open Data and Publications portal"
    accessed: "2025-12-27"
  - url: "https://ec.europa.eu/info/index_en"
    title: "European Commission — official site"
    accessed: "2025-12-27"
---

# About OCRP

## The Mission: Radical Competence

We know what it looks like. We know what it sounds like.

OCRP started because looking at the state of climate legislation often makes us say, "Oh, crap." The site keeps the domain ocrap.net because the name is memorable; the work is serious.

We saw Climate Action Plans citing dead links. We saw zoning codes based on outdated science. We saw critical mandates diluted by "weasel words" until they meant nothing.

We realized that the biggest threat to our future isn't just bad ideology—it's bad engineering.

We built this platform to cut through the noise. We use advanced AI, archival tools, and open-source intelligence to help you move governance from "Trust Us" to "Verify Everything."

## The Integrity Engine

We don't deal in "Truths" (which are debated) or "Facts" (which are politicized). We deal in Science and Integrity.

Our platform operates on a "Value Stack" that ensures every policy is sturdy enough for you to build a future on:

| The Layer | The Requirement |
| --- | --- |
| 1. The Science | Does it work? Claims need a source that a reader can open. AI prompts help editors compare claims with peer-reviewed studies, and a person decides. If the physics doesn't work, the policy shouldn't pass. |
| 2. The Life | Does it help? We strip away the jargon and frame policy as upgrades to human health, time, and community resilience. |
| 3. The Business | Does it pay? We prove the economic case and show how "Green Tape" is cheaper and less risky than the Red Tape of the status quo. |

## The Team

We are a coalition of the willing: developers, strategists, and—most importantly—You.

**Mike Gifford** — Chief Technology Officer (CTO)

The Architect of the Archive. Mike builds the machines that keep the system honest: open-source tools, the "Integrity Engine" scrapers, and preservation bots that ensure no government can "stealth edit" commitments. If a link is dead, Mike’s code has probably revived it via the Wayback Machine.

**Adam Hunt** — Chief Content Strategist

The Voice of the Rebellion. Adam translates "legalese" into human arguments. He turns dry zoning codes into compelling, science-backed narratives that win votes.

**You** — Citizen Lobbyist

The Engine of Change. The AI can find the error, but only you can stand up in a City Council meeting and demand it be fixed. You are the reason we built this platform.

## Wait, what does the name mean?

**nacronym** — noun | /næk-rə-nɪm/

A lexical construct that masquerades as an acronym but holds no allegiance to specific words. A sequence of capital letters designed to provoke the question, "Wait, what does that stand for?" only to be met with a shrug. Not-An-Acronym. See also: Backronym's rebellious cousin.

## Our Philosophy

**Don't reinvent the wheel.** Good climate policies already exist. Our job is to help people find them, debate them, and use them.

- **Start from what works.** We look for policies that have been tried somewhere, and we link to them.
- **Make the first draft easier.** A policymaker with a solid draft can start with the hard questions instead of a blank page.
- **Help people ask for more.** Activists can point to a policy that works in another community and ask for it in their own.
- **Show what is possible.** Seeing what works elsewhere builds demand for it at home.

AI is good at producing text. Governance needs people: deciding what we want, what has failed, and what we can learn from each other. That is why we ask you to [join the discussions on GitHub](https://github.com/Open-Climate-Resilience-Policies/OCRP/discussions).

## How the Library Is Compiled {#how-policies-are-made}

1. **Find a source.** Contributors look for legislation, municipal codes, and official reports. Anyone can [suggest a policy]({{ '/contribute/' | relative_url }}).
2. **Draft a model policy.** An AI tool reformats the source into our standard structure and makes it general enough to reuse. Some text is new, not copied from a law.
3. **Review it.** A person reviews the change before it is merged. AI prompts can help find weak wording and unsupported claims.
4. **Publish it, then keep correcting it.** Every change is recorded in the [public history on GitHub](https://github.com/Open-Climate-Resilience-Policies/OCRP/commits/main).

These are model policies and starting points. They are not legal advice. Policies marked "Status: Draft" still need work.

## AI Assistance & Quality Assurance {#quality-assurance}

Much of the policy content in this library was drafted or normalised with the help of AI language models. We believe transparency about this is essential—so here is exactly how it works and what safeguards are in place.

### How AI is used

- **Policy normalisation:** Raw policy text from legislation, municipal codes, and official reports is fed to AI tools to reformat it into our standard structure (problem statement, mandate, implementation guidance, enforcement, citations).
- **Gap analysis:** AI prompts and a script flag vague enforcement language, missing thresholds, and potential loopholes so human editors can strengthen them.
- **Link checking:** An automated test checks the links in every policy, in the text, under "Official Sources", and under "Background Reading", each time a change is proposed. It fails when a page is missing. It only warns when a website blocks automated visits, and it does not judge whether a website is authoritative.

### What AI does *not* do

- AI does **not** check that a source supports the claim it is attached to. People have to do that, and we have not finished doing it for every policy.
- AI does **not** have permission to invent citations or data. That is our rule, but AI tools can break it. In December 2026 we found citations that linked to unrelated papers, and we corrected or removed the ones we found.
- AI does **not** decide what is published. A person merges each change.
- AI does **not** have permission to weaken enforcement language. Our consistency checker flags vague terms ("encourage", "strive to"), but an editor has to run it and act on the result.

### The Integrity Engine

The Integrity Engine is a set of review roles. The first three are instructions that an editor gives to an AI tool. The fourth is a script that an editor runs. None of them runs automatically when a policy changes.

| Agent | Role | Use it for |
| --- | --- | --- |
| **The Scientist** | Compares claims with peer-reviewed evidence | Any health or engineering claim |
| **The CFO** | Stress-tests economic assumptions and supply-chain timelines | Any cost or procurement mandate |
| **The Sleep Doctor** | Reviews indoor temperature and public-health thresholds | Any housing or heat policy |
| **The Consistency Guardian** | Checks structure, links, overlap, and enforcement language | New or edited policies |

[See the full workflow, trust mechanisms, and how to run the checks yourself →](/integrity-engine/)

### Known limitations

Despite these safeguards, AI-assisted content can contain errors. Specifically:

- A cited source may be misrepresented or summarised inaccurately. A working link does not prove that the source supports the claim.
- Some policies still rely on background reading, such as Wikipedia, or on an organisation's home page.
- Numeric thresholds may be transcribed incorrectly.
- Legal terminology may not translate correctly across jurisdictions.

**If you find an error, please report it.** Use the "🚩 Report an Issue" button at the bottom of any page, or [open a GitHub Issue directly](https://github.com/Open-Climate-Resilience-Policies/OCRP/issues/new?labels=content-error&template=content_error.md&title=Content+error%3A+). We treat every credible correction as a priority.

---
