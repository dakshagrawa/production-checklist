# Human Review Readiness References (`#37`, `#38`)

Optional human-readiness references supporting the software lifecycle scope in `SCOPE.md`. Keep the two workflows below **explicitly separate**: an AI-assisted handoff checkpoint verifies alignment on a specific change before acceptance, while reviewer onboarding exercises help a human build understanding of an existing codebase path. Neither workflow replaces independent review, automated tests, accessibility/security checks, or explicit merge and deploy gates.

---

## Part 1: Opt-In AI-Assisted Change Handoff Checkpoint (`#37`)

Use optionally when reviewing an AI-assisted change alongside `ai-assisted-delivery-evidence.md`. Authors or reviewers may opt out based on change size and risk; keep complexity proportional to the diff.

### Checkpoint Flow

1. **Before acceptance or merge:** Briefly state in plain language:
   - intended behavior change,
   - one key tradeoff, assumption, or failure risk, and
   - how the change will be verified.
2. **After implementation:** Compare that statement directly against the actual diff and test evidence. Record any mismatch openly without hiding generated changes.
3. **Decision:** Record `aligned`, `mismatch-resolved`, or `opted-out` alongside the normal review gates.

### Synthetic Example

- **Change:** Cache an inline SVG button icon key so repeated `render()` calls skip unchanged `innerHTML` rewrites.
- **Pre-check statement:** "Keep button DOM stable on repeated renders so the `MutationObserver` stops re-triggering; tradeoff is one extra `data-*` attribute."
- **Diff & test comparison:** Diff adds `dataset.scContentKey` check and filters self-owned nodes in `MutationObserver`; unit test confirms unchanged renders keep the same SVG/label node references and live browser QA confirms clicks stay responsive.
- **Status:** `aligned` (checkpoint is optional and does not prove competence or substitute for automated tests or code review).

### Limits and Attribution

Motivated by the VibeWise concept post ([source post](https://www.threads.com/@ai.with.andrew/post/DfS_OVfkm62)). The cited study was not identified or verified, and third-party plugin behavior was not tested. Treat comprehension checkpoints strictly as an optional experiment, not proven learning or productivity gains. No VibeWise installation, extra permissions, or automatic approval is introduced.

---

## Part 2: Optional Code-Grounded Reviewer Onboarding Exercises (`#38`)

Separate from the handoff checkpoint above. Use optionally when onboarding a reviewer onto a risky, unfamiliar code path during actual software review (not as a general tutoring package).

### Exercise Format

1. Name the exact repository, revision, review goal, and cited file paths/tests.
2. Ask the reviewer to trace one concrete execution path or predict behavior for a specific edge case using only cited source evidence (never invented code).
3. Separate the reviewer's **answer / uncertainties** from **verified implementation behavior** and invite human feedback to correct wrong assumptions.
4. Keep exercises bounded and optional; completing an exercise never equals production approval, security expertise, or proven learning efficacy.

### Synthetic Example

- **Revision & path:** `production-checklist` @ `3e77573`, `tests/skills/test_repository_scope.py` (`test_readme_catalog_links_only_real_packages_and_keeps_web_identity`).
- **Prompt:** Trace what happens if a new folder `example-tool/SKILL.md` is added without updating the `## Current skill catalog` section of `README.md`.
- **Reviewer hypothesis (unverified):** "Probably prints a warning and passes."
- **Verified behavior & feedback:** `listed == actual` fails with `AssertionError` because `listed` omits `example-tool/SKILL.md` while `actual` discovers it via `ROOT.glob("*/SKILL.md")`. Update the catalog only when a reviewed skill actually exists.

### Limits and Attribution

Motivated by the conceptual distinction between mapping a codebase and understanding it ([source reel](https://www.instagram.com/reel/De1mAq9oaDP/)). The promoted repository and claimed educational efficacy were not independently inspected; no third-party learning tool is installed and no study result is asserted.
