# Production Checklist Reference Modules

This directory holds focused domain checklists extending `production-web-checklist/SKILL.md` without bloating the core orchestrator.

## Slug and Repository Decision (`PWC-SCOPE-RENAME`)

- **Repository:** Keep `dakshagrawa/production-checklist` (GitHub already redirects `dakshagrawa/agent-skills` here) so existing links, installs, and metadata stay unbroken.
- **Skill slug:** Keep `production-web-checklist/` intact to preserve compatibility with `README.md` catalog checks and existing consumer installs.
- **Modularization:** Add domain-specific guidance as standalone files under `references/` and keep `SKILL.md` focused on orchestration, anti-slop guardrails, and verification contracts.

## Module Index

| Module | Issue | Scope |
| :--- | :--- | :--- |
| [ai-assisted-delivery-evidence.md](ai-assisted-delivery-evidence.md) | Existing | Provenance notes for AI-assisted delivery guidance |
| [security-auth-checks.md](security-auth-checks.md) | Existing | Recovered login audit checks and Supabase qualifications |
| [ui-craft.md](ui-craft.md) | `#41` | Form geometry, empty/error states, avatars, radii/shadows/leading, IA, UX laws, visual pre-ship tests |
| [mobile-native.md](mobile-native.md) | `#42` | Responsive CSS primitives, interruption survival, network chaos, checkout/billing/onboarding/mobile-native flows |
| [security-auth.md](security-auth.md) | `#43` | Password-reset host-header hardening, session-derived identity, RLS/IDOR/deletion, zero-trust, deployed headers |
| [backend-devops.md](backend-devops.md) | `#44` | DB/API query performance, indexing, caching, scale-appropriate DevOps and observability readiness |
| [launch-handover-oss.md](launch-handover-oss.md) | `#45` | SaaS domain/email separation, OG/JSON-LD, legal/MoR reminders, conditional client handover and OSS launch checklists |
| [agent-verification.md](agent-verification.md) | `#46` | Outcome-first framing, explicit acceptance criteria, real-app verification, 3-failure cap, anti-bloat, skill hygiene |
| [code-quality-evidence.md](code-quality-evidence.md) | `#30` | Tool-agnostic code-quality coverage, status vocabulary, and hook/CI enforcement record |
| [form-states-matrix.md](form-states-matrix.md) | `#27`, `#28` | Form/navigation resilience matrix and content-state spacing survival checks |
| [a11y-interaction-examples.md](a11y-interaction-examples.md) | `#26`, `#33` | Loading/numeric-transition reduced-motion cases and hierarchical navigation/disclosure checks |
| [behavior-preservation-inventory.md](behavior-preservation-inventory.md) | `#34` | Multi-width before/after redesign QA inventory separating visual diffs from functional evidence |
| [traffic-proof-alignment.md](traffic-proof-alignment.md) | `#35` | Optional traffic-message to landing promise and verified-proof alignment review |
| [billing-ux-matrix.md](billing-ux-matrix.md) | `#36` | Conditional billing UX cases for charges, payment failures, invoices, proration, and cancellation |
| [human-review-readiness.md](human-review-readiness.md) | `#37`, `#38` | Opt-in AI-assisted change handoff checkpoint kept separate from optional reviewer onboarding exercises |
| [coverage-led-security-review.md](coverage-led-security-review.md) | `#31` | Optional coverage-led security review method with independent falsification and isolation gates |
| [component-qa-specimen.md](component-qa-specimen.md) | `#32` | Optional evidence-labeled measured component QA specimen distinguishing measured, computed, token, and estimated values |

## Planned Scope Tags

Core frontmatter tags remain stable for backwards compatibility (`web`, `design`, `accessibility`, `seo`, `security`, `performance`). Reference modules additionally cover `mobile`, `backend`, `devops`, and `verification` workflows.
