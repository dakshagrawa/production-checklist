# Form Resilience and Content-State Spacing Matrix

Extends `production-web-checklist/SKILL.md` Steps 4 and 11 (and complements
`references/ui-craft.md`). Use this reference to exercise real interaction
resilience and form-spacing survival across content and viewport states without
duplicating the core validation, accessibility, or spacing-token guidance.

## Part A: Interaction and Navigation Resilience Cases (`#27`)

Exercise relevant flows and record positive/negative outcomes plus unrun
platform checks (do not claim a defect in an untested product):

| Case | Scenario | Expected State / Verification Focus |
| --- | --- | --- |
| Repeat action | Double-click submit, press Enter repeatedly, or re-activate an async action | Prevent unintended duplicate mutations (idempotency/in-flight state) without permanently disabling recovery or trapping the user |
| Slow response & retry | Simulated slow/timeout network response followed by retry | Clear pending state, bounded timeout/cancel or retry path, no frozen control, and safe recovery if the first request eventually succeeds |
| Validation & server error | Invalid field input and server-rejected submission | Comprehensible error copy, programmatic field/error association, and predictable focus or status-region recovery |
| Conditional content preservation | Validation failure, transient network error, or retry after error | Preserve appropriate non-sensitive entered values so users do not retype; do **not** retain secrets (passwords, OTPs, payment details) beyond their intended lifetime |
| On-screen keyboard | Focus lower form fields on mobile/narrow viewports | Focused input, label, and error message remain reachable/unobscured when the virtual keyboard opens (note as unrun if tested only on desktop) |
| Theme readability | Light, dark, or forced-colors mode where supported | Borders, labels, placeholders, error states, and focus rings remain distinguishable |
| Browser back / forward | Submit, advance a step, then press Back and Forward | Expected history state, no accidental double-submit on reload/back, and clear stale-state handling |

## Part B: Spacing Across Content and Interaction States (`#28`)

Validate form grouping and programmatic associations using the **project's own
spacing tokens**. Example pixel gaps such as `8px`, `24px`, or `4px` are
strictly **illustrative creator examples, never normative standards**.

| State | What to Check |
| --- | --- |
| Default | Labels, controls, and field groups stay visually grouped and follow project tokens |
| Wrapped / long label | Multi-line labels remain clearly bound to their own input without colliding with the previous field |
| Localized copy | Longer translated labels, helper text, and button text wrap cleanly without clipping or horizontal overflow |
| Helper & error messages | Dynamically inserted help/error text does not overlap neighboring controls or shift unrelated interactive targets unexpectedly |
| Narrow & zoomed viewports | Reflow at narrow widths and 200% text resize keeps grouping intact; check target size separately from visual gaps and preserve visible keyboard focus |

Programmatic checks across all states:

- Keep explicit label, description (`aria-describedby`), and invalid/error
  associations intact when messages appear or disappear.
- Evaluate pointer/touch target size separately from visual spacing gaps (see
  `SKILL.md` Step 9 for WCAG 2.2 SC 2.5.8 vs preferred 44 by 44 CSS pixels).
- Do not infer WCAG conformance from spacing measurements alone.

## Evidence Note

Record which states were actually rendered and exercised, which platforms were
unrun (for example, iOS/Android virtual keyboards or screen readers), and any
deferred fixes. This reference does not assert a defect in any linked media or
product.
