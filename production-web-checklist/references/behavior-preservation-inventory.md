# Multi-Width Before-and-After Behavior Preservation Inventory

Optional redesign QA template extending `production-web-checklist/SKILL.md`
Step 11. It requires no framework-specific dependency or extra linter. Do not
assume a visual screenshot match proves accessibility, security, or functional
preservation.

## Workflow

1. **Before changes (baseline):** Record relevant routes, links and
   destinations, form fields and submissions, interactive handlers, heading
   hierarchy, focus order, and representative UI states across the agreed
   viewport widths.
2. **After changes:** Repeat the exact same critical journeys and rendered
   checks using matching `ID`, route, viewport, and state identifiers.
3. **Separate visual and functional evidence:** Store screenshot comparison
   notes separately from functional outcomes, console errors, and failed
   network requests.
4. **Classify every delta honestly** using:
   - `unchanged`: Observed behavior matches the baseline on the same case.
   - `intentional change`: Deliberate, reviewed change tied to the redesign
     brief (record rationale).
   - `lost behavior`: Missing or regressed route, link, handler, form behavior,
     heading, or focus step (treat as blocking until resolved or explicitly
     approved).
   - `unknown / unrun`: Not exercised, ambiguous result, or blocked by an
     unavailable environment (never report as passed).

## Example Baseline and After-State Inventory (Synthetic Template)

Replace bracketed entries with observed measurements. Use matching `ID` values
in both runs so comparisons stay auditable.

| ID | Route | Viewport | State / Journey | Baseline Check (Functional) | After Check (Functional) | Screenshot Note (Separate) | Console / Network Errors | Classification |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `HOME-1280-NAV` | `/` | `1280x720` | Header links, single `<h1>`, Tab focus order | All 5 links resolve; `<h1>` first; linear focus | Same 5 destinations; `<h1>` intact; skip link visible | New header spacing matches brief | 0 / 0 | `unchanged` |
| `HOME-390-MENU` | `/` | `390x844` | Open mobile menu, navigate, close with Escape | Menu opens, traps/returns focus, route loads | Menu opens, closes on Escape, focus returns | Drawer background updated | 0 / 0 | `intentional change` |
| `CONTACT-390-SUBMIT` | `/contact` | `390x844` | Required validation + submit + Thank You state | Empty submit blocked; valid submit reaches `/thank-you` | Valid submit drops query param; `/thank-you` not reached | Form visual diff clean | 0 / 1 (`400`) | `lost behavior` |
| `AUTH-1280-LOGOUT` | `/account` | `1280x720` | Sign out, press Back, retry protected endpoint | Session cleared; protected call returns `401` | Not exercised (no test account in this env) | N/A | N/A | `unknown / unrun` |

## Limits

- Visual parity does not prove accessibility, security, SEO, or data integrity.
- Partial route or viewport sampling covers only the recorded `ID` rows; list
  untested journeys and browsers explicitly.
