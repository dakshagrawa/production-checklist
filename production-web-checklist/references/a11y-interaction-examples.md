# Accessible Loading, Numeric Transitions, and Hierarchical Navigation Examples

Extends `production-web-checklist/SKILL.md` Steps 9 and 11 with focused review
cases. These are conditional verification examples, not a second blanket motion
rule or a mandatory navigation layout standard.

## Part A: Loading and Numeric-Transition Cases (`#26`)

Differentiate applicable W3C criteria by level and trigger; do not describe all
animation as prohibited:

- Automatically moving, blinking, or scrolling content lasting longer than five
  seconds (where applicable): [WCAG 2.2.2 Pause, Stop, Hide (Level A)](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html).
- Motion animation triggered by user interaction:
  [WCAG 2.3.3 Animation from Interactions (Level AAA)](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html)
  (enhanced criterion; note applicability rather than assuming every product
  targets AAA).

| Case | Setup | What to Verify |
| --- | --- | --- |
| Normal motion | `prefers-reduced-motion: no-preference` | Loading state is understandable, keyboard access remains intact, final numeric value settles cleanly and stays readable, and live regions do not announce every animation frame |
| Initial reduced motion | `prefers-reduced-motion: reduce` before page load | Non-essential transitions/count-ups settle immediately or use calm alternatives; loading remains understandable and final numeric values are immediately readable without hiding essential information |
| Live preference change | Toggle `prefers-reduced-motion` while the page stays open | Active or subsequent loading/numeric updates respect the updated preference without stuck counters, invisible text, or lost status communication |

Record actual rendered checks performed and any untested states (for example,
assistive-technology announcement behavior or specific browsers) rather than
implying conformance.

## Part B: Hierarchical Navigation and Disclosure-State Examples (`#33`)

Apply only where the interface contains nested navigation or collapsible
groups. **No universal two-level depth limit or fixed 32px row rule applies**;
choose hierarchy depth and row sizing for actual content and accessibility needs,
reusing `SKILL.md` Step 9 target-size guidance (24 by 24 CSS-pixel WCAG 2.2 AA
minimum or exception vs 44 by 44 CSS-pixel preferred target).

| Check | What to Verify |
| --- | --- |
| Link vs disclosure button | Separate navigation links (activate a destination) from expand/collapse buttons (toggle disclosure state); verify keyboard activation (Enter/Space as appropriate), visible focus, and exposed state (`aria-expanded` and controlled group) |
| Current destination | Active/current navigation is conveyed beyond color alone (for example, `aria-current="page"` plus a non-color visual cue such as weight, border, or marker) and remains distinguishable across supported themes |
| Nested expansion & route transitions | Test expanding/collapsing nested groups and navigating between routes at relevant narrow and wide widths; verify focus is not trapped or lost and disclosure state matches visible content |

Record untested keyboard or screen-reader combinations explicitly.
