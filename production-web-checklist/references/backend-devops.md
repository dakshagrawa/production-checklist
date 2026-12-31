# Backend Query Performance, DevOps Readiness, and Operational Hygiene

Extends `SKILL.md` Steps 10 and 11 with server-side performance and scale-appropriate operational checks. Do not require heavy infrastructure (such as Kubernetes or Terraform) for static sites or small personal projects.

## Database and API Query Hygiene

- Check hot API routes and server-rendered pages for N+1 queries; batch or join where appropriate.
- Add indexes for columns used in `WHERE`, `JOIN`, and `ORDER BY` clauses on growing tables.
- Cache expensive hot reads with explicit TTLs or invalidation triggers; avoid unbounded in-memory caches.
- Pair frontend asset optimization (compression, lazy-loading, code-splitting, CDN caching) with measured server/database latency checks.

## Scale-Appropriate Operational Readiness

Verify only the stages justified by the project's scale and risk:

- **Version control and CI/CD:** reproducible builds, automated lint/test/typecheck gates on PRs, and clear rollback steps.
- **Packaging and IaC:** deterministic lockfiles/containers when deploying services; infrastructure-as-code once manual console changes become error-prone.
- **Observability:** runtime error reporting, structured logs (redacted of secrets and PII), basic latency/availability metrics, and actionable alerts.
- **Integration and secrets:** integration tests covering tenant boundaries, safe secret injection (never hardcoded or committed), and explicit error budgets or SLO expectations for critical services.

## Verification Checklist

- [ ] Hot endpoints checked for N+1 queries and missing indexes.
- [ ] Expensive reads use bounded caching with clear invalidation.
- [ ] Logs and error handlers redact secrets, tokens, and personal data.
- [ ] Operational tooling matches project scale without unnecessary complexity.
