# Security, Auth Hardening, Tenant Isolation, and Zero-Trust Checks

Extends `SKILL.md` Step 8 and complements `references/security-auth-checks.md`. This checklist does not certify security compliance or replace a qualified security audit. Aligns with the planned `PWC-AUTH-v3` review checklist.

## Password-Reset Poisoning and Token Expiry

- Never build password-reset or magic-link URLs from untrusted request `Host`, `Origin`, or `X-Forwarded-Host` headers; use a strict server-configured canonical origin allowlist.
- Enforce short token expiration, single-use invalidation, and rate limiting on reset and verification endpoints.

## Server-Session Identity and Tenant Isolation

- Never trust client-supplied user IDs, role flags, or tenant IDs in request bodies, query params, or custom headers; derive actor identity exclusively from the verified server session.
- Keep service-role and admin database keys strictly off client bundles and public environments.
- Enforce Row-Level Security (RLS) or equivalent tenant scoping at the data layer in addition to route-level checks.
- Write explicit cross-user / IDOR tests proving User A cannot read, mutate, or delete User B's records.
- Implement genuine account and data deletion aligned with the data-flow inventory, not merely hiding rows in the UI.
- Terminate and revoke server sessions and refresh tokens on logout and password change (note any residual access-JWT lifetime honestly per `security-auth-checks.md`).

## Auth-Provider Restraint

- Prefer established authentication libraries or managed providers for new applications.
- Do not migrate a working auth system without a project-specific requirement and dedicated security review.

## Infrastructure Exposure and Zero-Trust

- Remove public inbound SSH and admin database ports where feasible; prefer outbound zero-trust tunnels/connectors or tightly IP-allowlisted bastions.

## Deployed Headers and Structured Audits

- Verify clickjacking protection (`frame-ancestors` / `X-Frame-Options`), CSP, HSTS, and `X-Content-Type-Options` on live deployed HTTP responses, not only inside local config files.
- Run a structured multi-phase security review covering AI-generated code paths before production launch. (Reference note only: `cloudflare/security-audit-skill`; do not auto-install.)

## Verification Checklist

- [ ] Password-reset links ignore spoofed `Host` / `X-Forwarded-Host` headers.
- [ ] Cross-user / cross-tenant IDOR test fails closed with 403/404.
- [ ] No service-role or admin keys appear in built browser assets.
- [ ] Logout and password reset invalidate active server sessions.
- [ ] Live deployed responses return expected HSTS, CSP, framing, and `nosniff` headers.
