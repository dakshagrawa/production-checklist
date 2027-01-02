# UI Craft, Form Geometry, States, and Visual Pre-Ship Checks

Extends `SKILL.md` Steps 3, 4, and 9. Numeric values below are pragmatic starting points to adjust for typeface, density, and brand direction rather than universal dogma.

## Form Inputs and Rhythm

- Keep persistent labels outside inputs; do not rely on placeholders as labels.
- Use a minimum 44px control height and at least 16px input text to avoid mobile auto-zoom.
- Provide visible keyboard focus indicators and at least 3:1 resting border contrast.
- Validate on blur (not prematurely on the first keystroke) and set semantic `type` and `autocomplete` attributes.
- Default spacing rhythm: 8px header-to-caption and label-to-input, 4px helper-text gap, 20px between inputs, 24px between content groups and primary actions.
- Keep inquiry and contact forms minimal; remove non-essential questions that drive abandonment.

## Empty and Error States

Cover five distinct empty-state intents instead of one blank box:

1. **First-time use:** clear starting action explaining what appears here.
2. **Zero search results:** recovery path and clear-query control.
3. **Contextual help:** short cue beside unfamiliar features.
4. **Completion confirmation:** calm acknowledgment when a queue is cleared.
5. **Gated feature:** honest upgrade/access prompt without dark patterns.

Always distinguish **zero filter matches** (show active filter chips plus `Clear all`) from **data load failure** (show an explicit error state plus `Try again`).

## Avatars

- Replace generic grey silhouettes with initials on a deterministic name-hash background color meeting contrast targets.
- Use circles for people and rounded squares for teams or organizations.
- Overlap stacked avatars roughly 30% with a 2px surface-colored ring; collapse to `+N` after four.
- Anchor presence/status dots at bottom-right with a cutout ring.

## Geometry, Spacing, Typography, and Shadows

- **Nested rounded corners:** `outer_radius = inner_radius + gap` (adjust visually for border widths and elliptical corners).
- **Shadows:** keep one consistent light direction, layer subtle contact and ambient shadows, grow offset and blur with elevation, use slight negative spread to limit lateral halo, and prefer color-tinted shadows over harsh flat black.
- **Line-height starting points:** 1.5x body, 1.25x subheadings, 1.0x headings, 0.9x display titles (tune manually for fonts with tall x-heights).
- **Scale:** 8px spacing grid (4px only for compact micro-details), 60/30/10 palette balance, 1.25 modular type scale.
- **Units:** choose intentionally (`rem` for type and root scaling, `px` for hairlines and radii, `%`, `vw`, or container units for layout).

## Navigation, Settings, Login, Pricing, and Dark Workspaces

- **Sidebars:** cap hierarchy at 2 levels, collapse to an icon rail on medium widths before hiding, roughly 32px rows, 14px labels / 12px section headings, align sub-items beneath parent labels.
- **Settings screens:** group flat rows into titled sections, display current values inline, signal drill-down rows with consistent chevrons.
- **Login/auth screens:** reduce clutter to a clear title, single primary flow, and concentric radii.
- **Pricing pages:** lead with key differentiating features, move exhaustive specs to a comparison table, and make the recommended plan unmistakable without fake urgency.
- **Dense dark workspaces:** prefer thin borders and layered surface values over heavy shadows, reserving one signal accent color.
- **Task-relevant extras:** add keyboard shortcuts, copy buttons, reading progress, back-to-top, or save-for-later only when they genuinely help the task.

## UX Laws, Hierarchy, Brand, and Motion Discipline

- Apply Fitts's, Hick's, and Jakob's laws; chunk content logically and reserve one signal color for interactive actions.
- Treat visual-trend lists as contextual guidance rather than rigid bans.
- Maintain brand consistency beyond the logo: cohesive palette, limited typography, and uniform photo lighting/editing.
- Use ease-out entrances, ease-in exits, and subtle springs rather than linear motion. Progressively enhance `document.startViewTransition` for theme switches while respecting `prefers-reduced-motion`.

## Pre-Ship Visual Tests

- **Logo legibility:** inspect at 16px, monochrome black, blurred, and white on dark background.
- **Page clarity:** run the squint test (hierarchy remains distinct), 5-second test (product purpose is obvious), and delete test (remove elements that do not protect the message).

## Verification Checklist

- [ ] Empty filter state (`Clear all`) differs visually and functionally from failed load (`Try again`).
- [ ] Nested rounded corners follow `outer_radius = inner_radius + gap`.
- [ ] Form inputs keep external labels, 44px height, >=16px text, and blur validation.
- [ ] Logo remains recognizable at 16px and in monochrome.
- [ ] Motion honors `prefers-reduced-motion`.
