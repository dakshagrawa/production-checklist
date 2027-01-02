# Coverage-Led Security Review Method (`#31`)

Optional methodology reference under `SCOPE.md` for structured source-wide security reviews. Diff-oriented reviews and control checklists alone do not establish source-wide audit coverage. This document is a review reference, **not** an executable auditing tool, certification, or guarantee of finding all vulnerabilities.

## Core Principles

1. **Explicit scope and coverage ledger:** Define architecture, trust boundaries, entry points, and in-scope units before starting. Track every unit as `reviewed`, `partial`, or `unreviewed` with exact file/line evidence locators. Never imply source-wide coverage from a sampled review.
2. **Evidence-separated finding states:** Keep three buckets strictly separate:
   - `confirmed`: reproduced or conclusively proven against the named revision within authorized scope.
   - `needs-validation`: plausible source hypothesis lacking safe reproduction or runtime evidence.
   - `rejected`: falsified by independent review with the disproving evidence cited.
3. **Independent falsification:** Require a second pass (or separate reviewer) to try to disprove each candidate finding before escalating it to `confirmed`, documenting exact reproduction scope and preconditions.
4. **Execution isolation gate:** Before running any target-controlled code or exploit reproduction, verify separately reviewed OS-enforced isolation feasibility, sanitized environment (no ambient secrets/tokens), resource/time/cost limits, and explicit network/filesystem allowlists. If isolation is unavailable, **leave leads as `needs-validation`**.

## Structured Example Findings (Synthetic)

| ID | Unit / Locator | State | Evidence Summary | Independent Falsification / Next Step |
| :--- | :--- | :--- | :--- | :--- |
| `SEC-01` | `webhook_server.py:L140-L152` | `confirmed` | Signature header read but compared using `==` instead of constant-time digest check; body size limit checked only after `rfile.read()`. | Reproduced oversized read path in isolated loopback test; replace with `hmac.compare_digest` and bounded pre-read check. |
| `SEC-02` | `export_job.py:L88-L102` | `needs-validation` | Worker constructs output path from `job.name` without explicit `resolve()` containment check. | Unclear whether upstream validator strips path separators; leave unvalidated until caller validation is traced or isolated test runs. |
| `SEC-03` | `admin_api.py:L42-L50` | `rejected` | Initial scan flagged missing auth decorator on `/healthz`. | Verified handler returns static `{"ok": true}` with zero DB/env reads and intentionally sits behind public readiness probe. |

## Attribution, Upstream Reuse, and Limits

Informed by methodology comparisons with [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) (context reel: [source reel](https://www.instagram.com/reel/De4nm5IE5PQ/)). Prior assessment reviewed README/directory-level material only, not full upstream source or validators; no audit, sandbox validation, or benchmark was run. Star/ranking claims are not evidence.

Any future reuse of upstream code or skills must pin an exact commit/revision, review its license and permissions, and pass security admission separately. This reference authorizes no automatic tool installation, external audit execution, or production changes. Distinct from tenant-isolation controls (`SKILL.md` Step 8) and web authentication guidance ([security-auth-checks.md](security-auth-checks.md)).
