# Tool-Agnostic Code-Quality Coverage and Enforcement Record

Extends `production-web-checklist/SKILL.md` Step 11 (and applies to broader
software-readiness repositories under `SCOPE.md`). Use this reference to record
what code-quality coverage exists, what actually ran, what remains unrun, and
how checks are enforced without prescribing any specific scanner or hook runner.

## Before Running or Recommending Any Check

1. Inspect actual repository scripts, manifests, and CI workflows first so you
   reuse existing coverage instead of layering duplicate tools.
2. Separate **approved task scope** from **tools currently available**. Adding
   this reference does not authorize installing, downloading, or executing any
   scanner, nor does finding a binary on `PATH` imply a global installation or
   pinned version across developer machines or CI.
3. Treat every finding from secret, dead-code, duplication, or dependency checks
   as a **triage candidate**, never an automatic deletion or blanket upgrade.

## Required Coverage Categories

Record each category below even when it is skipped or does not apply:

1. **Secret exposure and history review** (where authorized): current tree,
   delivered bundles/source maps, configs, and Git history. Never paste real
   secrets into reports or issues; store redacted evidence only.
2. **Unused code and unused dependencies**: dead exports, orphan files, unused
   packages, and stale configuration. Confirm dynamic imports, reflection, and
   build scripts before removing anything.
3. **Meaningful duplication**: non-trivial duplicated logic or validation rules
   worth consolidating (ignore intentional test fixtures or trivial boilerplate).
4. **Dependency and vulnerability checks**: lockfile hygiene, known advisories,
   and upgrade/exception owners.
5. **Hook and CI enforcement**: record whether checks run in local pre-commit /
   pre-push hooks, CI, or manual review. **Hooks orchestrate checks; they do
   not replace them** (hooks can be bypassed locally, so CI remains the
   authoritative enforcement gate where available).

## Status Vocabulary

Use exactly these statuses so evidence stays honest and comparable:

- `passed`: Executed on the target commit/tree within approved scope with no
  unacknowledged blocking findings.
- `not run`: Applicable and potentially available, but not executed in this
  run (state why).
- `unavailable on PATH`: Checked locally and not found on `PATH` (do not infer
  whether it is installed globally or elsewhere on the host; do not install
  without approval).
- `not applicable`: Does not apply to this repository or change scope (state
  the concrete reason).

## Example Evidence Record (Synthetic Template)

Replace every bracketed value and synthetic row below with observed evidence
before citing it as a real verification record.

| Category | Tool / Version / Scope | Baseline | Status | Findings & Triage | Owner | Exceptions / Rationale | Enforcement (Hook / CI) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Secret exposure / history | Example: repo-configured secret check vX.Y (staged diff only; history not authorized) | Clean on `main` @ `<sha>` | `passed` | 0 real secrets; 1 test fixture placeholder confirmed synthetic | `<owner>` | History scan deferred pending scope approval | Pre-commit hook (advisory) + CI required job |
| Unused code / dependencies | Example: project static analysis script (not configured in repo) | None | `not run` | Pending approved scope and baseline | `<owner>` | None recorded | None |
| Meaningful duplication | Example: duplication check binary | None | `unavailable on PATH` | Not evaluated; do not assume missing globally | `<owner>` | Manual diff review performed instead | Manual review only |
| Dependency / vulnerability | Example: ecosystem audit command against lockfile | 0 high/critical on prior release | `passed` | 1 low-severity transitive advisory triaged; no fix upstream | `<owner>` | Re-evaluate on next dependency refresh | Weekly CI schedule |
| Enforcement boundary | Repository CI + optional local hooks | Required CI checks active on `main` | `not applicable` | Static docs-only PR; runtime/build scanners skipped | `<owner>` | Hooks do not substitute for CI gates | Branch protection + CI |

## Verification Notes

- Record unrun checks, partial coverage, and scope exclusions explicitly.
- Do not install or run third-party scanners solely because this reference is
  loaded.
- Do not treat a clean record as a security audit, compliance certification, or
  guarantee of defect-free code.
