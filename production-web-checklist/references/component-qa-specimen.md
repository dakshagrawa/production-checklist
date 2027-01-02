# Measured Component QA Specimen (`#32`)

Optional browser-QA output template connecting a single named component screenshot to explicitly labeled measurements and unknowns. Use only after naming a real component; this template introduces no new measurement runtime and prescribes no third-party kit or tool installation.

## Specimen Header

- **Component:** `StatusBanner` (synthetic example; replace with real component name)
- **Source revision:** `abc1234` (record exact commit when known, otherwise `unknown`)
- **Screenshot reference:** `status-banner-390-light.png`
- **Viewport & DPR:** `390 x 844 CSS px`, `devicePixelRatio: 2`
- **Interaction state:** `default / warning` (never infer hover, focus, error, or dark states from one frame)

## Evidence-Labeled Property Table (Synthetic)

| Callout | Coord `(x, y, w, h)` CSS px | Property | Value | Evidence Label | Source / Method |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `A` | `(16, 24, 358, 64)` | Rendered box | `358 x 64 px` | `measured` | `getBoundingClientRect()` on `[data-qa="status-banner"]` |
| `B` | `(28, 36, 334, 40)` | Padding | `12px 16px` | `computed` | `getComputedStyle(el).padding` |
| `C` | `(16, 24, 358, 64)` | Border radius | `var(--radius-md)` (`8px` target) | `intended-token` | Design token spec (verify against `computed` separately) |
| `D` | `(28, 36, 20, 20)` | Icon visual balance | Appears slightly high by ~1-2px | `estimated` | Visual inspection of screenshot only (unmeasured) |

## Evidence Label Definitions

- `measured`: observed directly from rendered layout boxes (`getBoundingClientRect()`, scroll widths, pointer checks).
- `computed`: resolved runtime CSS value (`getComputedStyle()`).
- `intended-token`: target value specified in design tokens or specs, not yet confirmed in runtime output.
- `estimated`: subjective observation from pixels only; never report as an exact measurement.

## Clipping, Unknowns, and Limits

- **Observed clipping/overflow:** None observed at `390px` for short one-line warning copy; multi-line overflow remains `untested`.
- **Unknowns:** Behavior at `320px`, `1280px`, `200%` text resize, dark mode, keyboard focus ring, screen-reader announcement, and loading/error states cannot be inferred from a single screenshot.

## Attribution and Limits

Inspired by the canonical format post ([Janm UX Threads post](https://www.threads.com/@janm_ux/post/DfP5QZ7gGDt)). The advertised skill and full kit remain unidentified (title only was exposed); this document defines a vendor-neutral output format using standard browser APIs.
