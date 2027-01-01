# FEATURES.md

Canonical index of user-visible behavior for OCRP.  
Each behavior must be:

1. Written as a user story with a stable Story ID.
2. Captured in Gherkin (`/home/runner/work/OCRP/OCRP/features/*.feature`).
3. Covered by executable Playwright behavior tests (`/home/runner/work/OCRP/OCRP/tests/behavior/`).

## Story Index

| Story ID | User Story | Gherkin Feature | Playwright Coverage | Status |
|---|---|---|---|---|
| BDD-001 | As a visitor, I can search the policy library so I can quickly find relevant policies. | `/home/runner/work/OCRP/OCRP/features/search-policies.feature` | `/home/runner/work/OCRP/OCRP/tests/behavior/core-user-journeys.spec.js` (`BDD-001`) | Pilot |
| BDD-002 | As a visitor, I can open a policy detail page from the library so I can read full requirements and sources. | `/home/runner/work/OCRP/OCRP/features/view-policy-details.feature` | `/home/runner/work/OCRP/OCRP/tests/behavior/core-user-journeys.spec.js` (`BDD-002`) | Pilot |
| BDD-003 | As a visitor, I can paginate the policy library so I can browse all entries in manageable pages. | `/home/runner/work/OCRP/OCRP/features/browse-policy-library.feature` | `/home/runner/work/OCRP/OCRP/tests/behavior/core-user-journeys.spec.js` (`BDD-003`) | Pilot |
| BDD-004 | As a visitor, I can read a policy page without it asking for my location or contacting other sites so my privacy is protected. | `features/policy-page-privacy.feature` | `tests/behavior/core-user-journeys.spec.js` (`BDD-004`) | Pilot |
| BDD-005 | As a keyboard user, I land on the first policy after changing page so I do not lose my place. | `features/keyboard-use.feature` | `tests/behavior/core-user-journeys.spec.js` (`BDD-005`) | Pilot |
| BDD-006 | As a keyboard user, I can press Escape to close the Policy Assistant and its hint so it does not cover the page. | `features/keyboard-use.feature` | `tests/behavior/core-user-journeys.spec.js` (`BDD-006`) | Pilot |
| BDD-007 | As a visitor, I can tell primary sources from background reading so I can judge what a policy is based on. | `features/view-policy-details.feature` | `tests/behavior/core-user-journeys.spec.js` (`BDD-007`) | Pilot |
| BDD-008 | As a visitor using light or dark mode, I can read search results with sufficient contrast. | `features/search-policies.feature` | `tests/behavior/core-user-journeys.spec.js` (`BDD-008`) | Pilot |
| BDD-009 | As a visitor, I can choose System, Light, or Dark theme and have it persist and follow my OS when System is selected. | `features/theme-preferences.feature` | `tests/behavior/theme-preferences.spec.js` (`BDD-009`) | Pilot |
| BDD-010 | As a visitor, the site respects reduced-motion and forced-colour preferences. | `features/theme-preferences.feature` | `tests/behavior/theme-preferences.spec.js` (`BDD-010`) | Pilot |
| BDD-011 | As a visitor, I can filter and sort the policy library and share the filtered state through the URL. | `features/browse-policy-library.feature` | `tests/behavior/knowledge-layer.spec.js` (`BDD-011`) | Pilot |
| BDD-012 | As a visitor, I can follow related policy links and topic hubs from a policy page. | `features/view-policy-details.feature` | `tests/behavior/knowledge-layer.spec.js` (`BDD-012`) | Pilot |
| BDD-013 | As a visitor, I can browse policy ideas and see their related policies and topics. | `features/policy-ideas.feature` | `tests/behavior/knowledge-layer.spec.js` (`BDD-013`) | Pilot |
| BDD-014 | As a visitor, I can view policy media with a meaningful text alternative and visible caption. | `features/view-policy-details.feature` | `tests/behavior/knowledge-layer.spec.js` (`BDD-014`) | Pilot |
| BDD-015 | As a visitor, I can compare standardized equity and cost summaries on policy pages. | `features/view-policy-details.feature` | `tests/behavior/knowledge-layer.spec.js` (`BDD-015`) | Pilot |

## Traceability Rules

- Any change to user-facing behavior in templates, pages, policies index, or tools must update this file.
- Any new Story ID must include:
  - at least one `.feature` scenario;
  - at least one Playwright behavior test;
  - a mapping row in this index.
- CI enforces parity between feature specs and behavior tests to prevent drift.

## Scope for Current Pilot

- Search journey: `/search/`
- Search theme contrast: `/search/?q=climate` in light and dark mode
- Policy detail journey: `/policies/` -> specific policy page
- Interactive library journey: `/policies/` pagination controls
- Privacy: policy pages, with the Policy Assistant open
- Keyboard use: library pagination and the Policy Assistant
