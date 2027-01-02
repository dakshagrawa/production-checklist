# Launch Hygiene, Legal/MoR Reminders, Client Handover, and OSS Release Checklists

Extends `SKILL.md` Steps 6, 7, and 10. Legal and tax bullets below are reminders for review, never legal compliance certifications; consult qualified counsel when operating a real business or handling regulated data.

## Pre-Launch SaaS Domain and Email Separation

- Consider hosting the marketing site on the apex domain and the authenticated SaaS app on a dedicated subdomain.
- Separate marketing email sending domains from transactional email domains to protect deliverability reputation.
- Confirm `robots.txt` matches indexing intent (block staging/private routes, allow public marketing pages) and submit `sitemap.xml` to Search Console.

## Open Graph and Identity Structured Data

- Verify `og:title`, `og:description`, and `og:image` render cleanly as rich link cards on messaging and social previews rather than bare URLs.
- For personal or founder sites, add verified `Person` JSON-LD with consistent profile links, validate structured data, and confirm indexing status in Search Console.

## Pre-Launch Legal, Privacy, and Merchant-of-Record Reminders

- Cover Terms of Service (fulfillment, refunds, liability/warranty), Privacy Policy, Cookie disclosures, age consent where relevant, licensed assets, and real user data-deletion flows.
- Confirm payment and tax model explicitly (such as a direct processor like Stripe versus a Merchant-of-Record such as Polar, plus applicable VAT/sales tax and privacy regimes such as GDPR/CCPA).
- Flag qualified lawyer review explicitly; do not claim legal compliance.

## Client Handover Checklist (Conditional: client deliveries only)

- Test the live production site end to end (forms, links, auth, payments, emails).
- Transfer domain, hosting, analytics, and repository ownership safely; rotate temporary credentials.
- Deliver source code, editable design assets, and brand files.
- Document recurring hosting, domain, and third-party vendor costs.
- Walk the owner through routine updates and record written handover confirmation.

## Open-Source Repository Launch Checklist (Conditional: public repos only)

- Clear README with a concise visual/demo, one-command quickstart, and live demo link if applicable.
- License file, GitHub repository topics, and social preview image.
- Passing CI checks and clean secrets scan before flipping visibility to public.
