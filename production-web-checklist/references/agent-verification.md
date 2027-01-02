# Agent Execution Discipline, Verification, Anti-Bloat, and Skill Hygiene

Extends `SKILL.md` How to Run and Step 11 so coding agents ship durable, verified improvements without regressions, bloat, or false-green passes.

## Outcome-First Framing and Explicit Acceptance Criteria

- Frame tasks around desired outcomes and invariants, not only surface symptoms.
- Lock design-system tokens before generating UI components or screens.
- End UI and design prompts with explicit, testable acceptance criteria (no duplicate information, consistent radii and shadows, legible button height with no text clipping, explicit breakpoints).

## Independent Real-App Verification and Escalation Cap

- Exercise changes through the real running application (and visual localhost review when collaborating with a human), not just static inspection or mocks.
- Keep verification checks independent from the change under evaluation.
- Stop and escalate after 3 failed attempts at the same checkpoint instead of looping blindly.

## Anti-Bloat and Architectural Replacement

- Replace broken v1 implementations cleanly instead of layering v2 workarounds on top.
- Prefer event-driven updates or subscriptions over aggressive polling when the architecture permits.
- Run periodic cleanup and consistency passes to strip dead code, unused deps, and agent-generated bloat.

## Decision Memory and Skill Hygiene

- Record consequential architecture and tradeoff decisions plus concise handover context instead of noisy play-by-play logs.
- **Skill hygiene:** when editing this checklist or any skill, diagnose root causes and prune redundant or conflicting rules rather than reflexively appending more prose.

## Verification Checklist

- [ ] Acceptance criteria are concrete and verified against the running app.
- [ ] Fix replaces root-cause code rather than stacking a workaround.
- [ ] No unused code, dead flags, or duplicate guidance introduced.
- [ ] Checkpoints stop and escalate after 3 repeated failures.
