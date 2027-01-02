from pathlib import Path
import re

import yaml

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "production-web-checklist" / "SKILL.md"


def read_skill():
    return read_skill_file(SKILL)


def read_skill_file(path):
    content = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(?P<frontmatter>.*?)\n---\n(?P<body>.+)\Z", content, re.DOTALL)
    assert match, f"{path} must have YAML frontmatter at byte zero"
    frontmatter = yaml.safe_load(match.group("frontmatter"))
    assert isinstance(frontmatter, dict)
    return content, frontmatter, match.group("body")


def test_frontmatter_has_repository_contract():
    _, frontmatter, body = read_skill()

    assert frontmatter["name"] == "production-web-checklist"
    description = frontmatter["description"]
    assert description.endswith(".")
    assert len(description) <= 60
    assert frontmatter["version"] == "0.4.9"
    assert frontmatter["author"].startswith("Daksh Agrawal")
    assert frontmatter["license"] == "MIT"
    assert frontmatter["platforms"] == ["linux", "macos", "windows"]
    hermes = frontmatter["metadata"]["hermes"]
    assert hermes["tags"] == ["web", "design", "accessibility", "seo", "security", "performance"]
    assert hermes["related_skills"] == []
    assert body.strip()


def test_description_stays_self_contained_before_catalog_truncation():
    description = read_skill()[1]["description"]
    assert len(description) <= 57
    assert description.endswith("security.")


def test_body_contains_actionable_sections_in_order():
    body = read_skill()[2]
    sections = [
        "## When to Use",
        "## Prerequisites",
        "## How to Run",
        "## Quick Reference",
        "## Procedure",
        "## Output Contract",
        "## Pitfalls",
        "## Verification",
    ]
    positions = [body.index(section) for section in sections]
    assert positions == sorted(positions)

    procedure = body[body.index("## Procedure") : body.index("## Output Contract")]
    steps = re.findall(r"^\d+\. \*\*[^\n]+", procedure, flags=re.MULTILINE)
    assert len(steps) == 12
    assert procedure.count("**Complete when:**") == len(steps)


def test_skill_documents_hermes_agent_tool_and_safety_workflow():
    body = " ".join(read_skill()[2].split())
    for phrase in [
        "Hermes Agent operating rules",
        "tools actually exposed in the session",
        "skills_list",
        "skill_view",
        "clarify",
        "browser_navigate",
        "browser_exec",
        "execute_code",
        "delegate_task",
        "A child has a fresh conversation",
        "generic browser fields",
        "browser_vault_list",
        "browser_vault_fill",
        "browser_vault_enter_code",
        "Passing tests is not release authorization",
        "read back the exact target",
    ]:
        assert phrase in body


def test_skill_does_not_include_machine_paths_or_em_dash():
    content = read_skill()[0]
    assert "—" not in content
    assert not re.search(r"(?:/home/|/Users/|[A-Za-z]:\\\\)", content)
    assert len(content) <= 100_000


def test_repository_docs_and_test_entrypoint_exist():
    assert (ROOT / "README.md").is_file()
    assert (ROOT / "CONTRIBUTING.md").is_file()
    assert (ROOT / "SECURITY.md").is_file()
    assert (ROOT / "CHANGELOG.md").is_file()
    assert (ROOT / "scripts" / "run_tests.sh").is_file()
    assert (ROOT / ".github" / "workflows" / "ci.yml").is_file()


def test_user_supplied_design_transcript_is_preserved_as_evidence():
    evidence = (ROOT / "production-web-checklist" / "references" / "ai-assisted-delivery-evidence.md").read_text(encoding="utf-8")
    assert "https://www.instagram.com/p/Ddhl5TzynaO/" in evidence
    for phrase in [
        "Harsh gradients, lucite icons",
        "It's not X, it's Y.",
        "No real product demos.",
        "No skeleton loaders.",
        "No TOS. No privacy policy.",
    ]:
        assert phrase in evidence


def test_ci_uses_immutable_actions_and_checks_the_change_range():
    workflow = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    assert re.search(r"uses: actions/checkout@[0-9a-f]{40}", workflow)
    assert re.search(r"uses: actions/setup-python@[0-9a-f]{40}", workflow)
    assert 'git diff --check "$BASE_SHA" HEAD' in workflow
    assert 'BEFORE_SHA: ${{ github.event.before }}' in workflow
    assert 'git diff --check "$BEFORE_SHA" HEAD' in workflow
    assert 'ROOT_SHA="$(git rev-list --max-parents=0 HEAD | tail -n 1)"' in workflow
    assert 'git diff-tree --check --root -r "$ROOT_SHA"' in workflow
    assert 'git diff --check "$ROOT_SHA" HEAD' in workflow


def test_every_top_level_skill_has_a_valid_contract():
    skill_files = sorted(ROOT.glob("*/SKILL.md"))
    assert skill_files
    skill_names = {path.parent.name for path in skill_files}

    for path in skill_files:
        content, frontmatter, body = read_skill_file(path)
        assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", frontmatter["name"])
        assert frontmatter["name"] == path.parent.name
        assert re.fullmatch(r"\d+\.\d+\.\d+", str(frontmatter["version"]))
        assert isinstance(frontmatter["description"], str)
        assert len(frontmatter["description"]) <= 60
        assert frontmatter["description"].endswith(".")
        assert frontmatter["author"]
        assert frontmatter["license"]
        assert frontmatter["platforms"]
        hermes = frontmatter["metadata"]["hermes"]
        assert hermes["tags"]
        assert set(hermes.get("related_skills", [])) <= skill_names
        assert body.strip()
        assert len(content) <= 100_000


def test_skill_preserves_explicit_original_requirements():
    content, _, body = read_skill()
    content = " ".join(content.split())
    required_phrases = [
        "purple gradients",
        "blue-purple gradients",
        "aurora backgrounds",
        "glassmorphism",
        "floating analytics dashboards",
        "generic abstract 3D shapes",
        "pill-shaped buttons",
        "Framer-style startup hero sections",
        "generic feature-card grids",
        "bento box layouts",
        "cursor animations",
        "raw emojis as UI icons",
        "fake customer counters",
        "fake metrics",
        "fake reviews",
        "fake urgency",
        "stock imagery that implies an untrue",
        "Do not treat a visual trend as a requirement",
        "Made with AI",
        "default framework titles",
        "em dash punctuation",
        "Unlock",
        "Supercharge",
        "Streamline",
        "Seamless",
        "Revolutionise",
        "Leverage",
        "Transform your business",
        "Cutting-edge",
        "All-in-one platform",
        "Powerful solution",
        "Next-generation",
        "Elevate your workflow",
        "We help businesses grow",
        "exactly one clear, compelling primary CTA above the fold",
        "unique page title",
        "unique meta description",
        "canonical tag",
        "canonical tags across all pages",
        "LocalBusiness",
        "Organization",
        "BreadcrumbList",
        "sitemap.xml",
        "robots.txt",
        "llm.txt",
        "Twitter Card",
        "1200x630",
        "visible breadcrumb navigation",
        "Privacy Policy",
        "Terms & Conditions",
        "Terms and Conditions",
        "Cookie Policy",
        "Refund Policy",
        "form-consent opt-in checkboxes",
        "cookie-consent banner",
        "Google Analytics",
        "physical address",
        "business registration information",
        "copyright licenses",
        "Force HTTPS",
        "honeypot",
        "CAPTCHA",
        "XSS",
        "SQL-injection",
        "bcrypt",
        "Argon2",
        "RBAC",
        "Content Security Policy",
        "HSTS",
        "X-Frame-Options",
        "X-Content-Type-Options",
        "strict CORS",
        "Case Study",
        "FAQ",
        "Team with real team photos",
        "Location, Map, and Directions",
        "Thank You page",
        "response-time promise",
        "sticky CTA bar",
        "WCAG 2.1 AA",
        "descriptive `alt` text",
        "custom-domain",
        "custom, helpful 404",
        "WebP or AVIF",
        "production source maps",
        "browser console errors",
        "mobile, tablet, and desktop",
        "Strategy Snapshot",
        "Three Creative Directions",
        "Chosen Direction",
        "Complete Website Build",
        "durable product brief",
        "smallest useful workflow",
        "AI-assisted",
        "human-reviewed",
        "handoff contracts",
        "idempotency",
        "kill switch",
        "prompt or user-content transfer",
        "generated HTML",
        "human-correction rate",
        "sample `curl` request",
        "visual references",
        "spacing rhythm",
        "real 404",
        "copy-to-clipboard",
        "UTM handling",
        "crawlable rendering",
        "cold response",
        "remove accidental `noindex` tags",
        "one H1 per page",
        "fix the broken links",
        "compress images",
        "Core Web Vitals",
        "Google Search Console",
        "ethical, quality-led backlink strategy",
        "AI feature theater",
        "Small-detail theater",
        "foreground the actual product",
        "inspect it at desktop and mobile widths",
        "quickly generated login screen",
        "server-side authorization",
        "operation-specific policies",
        "Harsh or rainbow gradients",
        "pure-white page background",
        "default purple- and-black themes",
        "Inter, Geist, or Space Grotesk",
        "Drop shadows on every component",
        "liquid-glass effects",
        "Checkmark bullets",
        "Do not default to Lucide just because it is bundled",
        "It's not X, it's Y",
        "three pricing tiers",
        "truthful working demo",
        "Hover animations everywhere",
        "Use a skeleton when it helps communicate genuine asynchronous work",
    ]
    missing = [phrase for phrase in required_phrases if phrase.lower() not in content.lower()]
    assert not missing, f"requirements missing from skill: {missing}"

    procedure = body[body.index("## Procedure") : body.index("## Output Contract")]
    matches = list(re.finditer(r"^\s*(\d+)\. \*\*[^\n]+", procedure, flags=re.MULTILINE))
    steps = {
        int(match.group(1)): procedure[match.start() : matches[index + 1].start() if index + 1 < len(matches) else None]
        for index, match in enumerate(matches)
    }
    assert set(steps) == set(range(1, 13))

    requirements_by_step = {
        1: ["durable product brief", "critique missing assumptions", "smallest useful workflow"],
        2: ["Business name", "Target audience", "Brand personality", "Available proof", "Design constraints", "smallest useful workflow"],
        3: ["Do not use the following patterns", "Never use em dash punctuation", "generic abstract 3D shapes", "cursor animations", "fake urgency", "stock imagery that implies an untrue", "Do not treat a visual trend as a requirement", "visual references", "spacing rhythm", "foreground the actual product", "inspect it at desktop and mobile widths", "Checkmark bullets", "Do not default to Lucide just because it is bundled", "It's not X, it's Y", "three pricing tiers", "Hover animations everywhere", "truthful working demo"],
        4: ["success, loading, empty", "exactly one clear, compelling primary CTA above", "sticky CTA bar", "content or task does not justify", "document the specific rationale", "input/output contract", "handoff contracts", "idempotency", "real 404", "copy-to-clipboard", "UTM handling", "Use a skeleton when it helps communicate genuine asynchronous work"],
        5: ["Hero headline", "Case Study", "FAQ", "Team with real team photos", "Thank You page", "smallest useful flow", "input-to-output walkthrough"],
        6: ["Exactly one clear `<h1>` tag per page", "unique page title", "unique meta description", "canonical tags across all pages", "remove accidental `noindex` tags", "one H1 per page", "fix the broken links", "compress images", "Core Web Vitals", "Google Search Console", "ethical, quality-led backlink strategy", "LocalBusiness", "BreadcrumbList", "Generate valid `sitemap.xml`", "crawlable rendering", "cold response"],
        7: ["build standalone Privacy Policy", "form-consent opt-in checkboxes", "cookie-consent banner", "Properly set up and verify analytics tracking", "copyright licenses", "provider, model, API key boundary", "prompt or user-content transfer"],
        8: ["Force HTTPS", "client and server", "bcrypt or Argon2", "strict RBAC", "Content Security Policy", "HSTS", "X-Frame-Options", "X-Content-Type-Options", "generated HTML", "kill switch", "quickly generated login screen", "operation-specific policies"],
        9: ["WCAG 2.1 AA", "Keyboard operation", "Every image has an intentional alt value", "44 by 44 CSS-pixel"],
        10: ["custom-domain", "custom, helpful 404", "WebP or AVIF", "production source maps", "browser console errors", "full custom favicon set", "mobile, tablet, and desktop", "human-correction rate"],
        12: ["Strategy Snapshot", "Three Creative Directions", "Chosen Direction", "Complete Website Build and Verification", "A. Direction Name", "F. Risks and Tradeoffs", "If independent work was delegated", "checking the corresponding files"],
    }
    for step_number, phrases in requirements_by_step.items():
        step_text = " ".join(steps[step_number].split()).lower()
        missing_in_step = [phrase for phrase in phrases if phrase.lower() not in step_text]
        assert not missing_in_step, f"requirements misplaced or weakened in step {step_number}: {missing_in_step}"

    assert "Do not use" in steps[3]
    assert all("Complete when:" in text for text in steps.values())


def test_auth_revision_preserves_scope_sources_and_qualifications():
    content, frontmatter, _ = read_skill()
    normalized = " ".join(content.split())
    assert frontmatter["metadata"]["hermes"]["homepage"] == "https://github.com/dakshagrawa/production-web-checklist"
    assert "`references/ai-assisted-delivery-evidence.md`" in content
    assert "`references/security-auth-checks.md`" in content
    for phrase in ["verified authentication", "each requested object and operation", "cross-user or cross-tenant", "residual access-token lifetime", "HTTP status, response body, timing", "Only for Supabase-backed apps", "least-privilege grants", "operation-specific policies", "remain valid until expiry"]:
        assert phrase in normalized
    reference = (SKILL.parent / "references" / "security-auth-checks.md").read_text(encoding="utf-8")
    for phrase in ["PWC-AUTH-v2", "instagram_DdKWKlaSosL", "## General checks", "## Supabase-specific qualifications", "## Future additions and maintenance", "not a full security audit", "already-issued access JWTs", "until expiry", "supabase.com/docs/guides/auth/signout", "cheatsheetseries.owasp.org"]:
        assert phrase in reference
    assert not re.search(r"t_[0-9a-f]{8}|/home/|/Users/|discord\.com/channels/", reference)
    evidence = (SKILL.parent / "references" / "ai-assisted-delivery-evidence.md").read_text(encoding="utf-8")
    assert "2026-09-21" in evidence
    assert "2026-11-02" in evidence
    assert "[security auth checks](security-auth-checks.md)" in evidence
    assert "offered audit prompt remains unavailable and unverified" in evidence


def test_package_readme_documents_contributions_and_distribution():
    readme_path = SKILL.parent / "README.md"
    readme = readme_path.read_text(encoding="utf-8")
    normalized = " ".join(readme.split())
    for phrase in ["canonical URL", "primary-source verification", "provider-specific qualifications", "access-token invalidation", "offline regression tests", "frontmatter version", "author credit", "native skill security validation", "does not automatically update", "community distribution", "maintainers decide", "YAML skill bundle"]:
        assert phrase in normalized
    assert "bash scripts/run_tests.sh tests/skills/test_production_web_checklist_skill.py -q" in readme
    assert "bash scripts/run_tests.sh -q" in readme
    assert "git diff --check" in readme
    assert not re.search(r"t_[0-9a-f]{8}|/home/|/Users/|discord\.com/channels/", readme)
    for target in re.findall(r"\]\(([^)]+)\)", readme):
        if target.startswith("https://"):
            continue
        resolved = (readme_path.parent / target).resolve()
        assert resolved.is_relative_to(ROOT.resolve())
        assert resolved.is_file(), target


def test_anti_slop_guidance_is_consistent_and_contextual():
    _, _, body = read_skill()
    step3 = " ".join(
        body[body.index("3. **Set the anti-slop design") : body.index("4. **Implement without behavior drift")].split()
    )
    assert "The only listed exception is a bento box layout" not in step3
    assert "non-negotiable constraints; fabricated proof always fails" in step3
    assert "correlated anti-slop signals, not universal bans or proof of AI authorship" in step3
    assert "documented brand-specific rationale for any individual pattern" in step3
    assert "A common font or icon library alone does not establish authorship or quality" in step3


def test_wcag_22_target_resize_and_zoom_checks():
    _, _, body = read_skill()
    step9 = " ".join(
        body[body.index("9. **Verify WCAG 2.1 AA") : body.index("10. **Check performance")].split()
    )
    assert "https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum" in step9
    assert "https://www.w3.org/WAI/WCAG22/Understanding/resize-text" in step9
    assert "24 by 24 CSS pixels" in step9
    assert "44 by 44 CSS-pixel" in step9
    assert "not the universal WCAG AA minimum" in step9
    assert "200%" in step9
    assert "captions and images-of-text exceptions" in step9
    assert "Preserve user-initiated zoom" in step9
    assert "never add `user-scalable=no`" in step9


def test_conditional_cross_tenant_authorization_checks():
    _, _, body = read_skill()
    step8 = " ".join(
        body[body.index("8. **Harden every security boundary") : body.index("9. **Verify WCAG 2.1 AA")].split()
    )
    assert "Only when the application actually has tenant-scoped data or operations" in step8
    assert "do not prescribe multi-tenancy for single-tenant apps" in step8
    assert "never trust a client-supplied tenant ID as proof of membership" in step8
    assert "at least two isolated test tenants" in step8
    assert "direct resource identifiers and list responses" in step8
    assert "explicitly permitted sharing or administrative paths work" in step8
    assert "without requiring any specific database, row-level-security feature, or cloud provider" in step8
    assert "do not claim certification or exhaustive coverage from a sample" in step8
    assert "https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html" in step8


def test_code_quality_evidence_record_and_references_index():
    skill = read_skill()[0]
    assert "`references/README.md`" in skill
    assert "`references/code-quality-evidence.md`" in skill

    index_path = SKILL.parent / "references" / "README.md"
    index = index_path.read_text(encoding="utf-8")
    ref_files = sorted(
        p.name for p in (SKILL.parent / "references").glob("*.md") if p.name != "README.md"
    )
    for name in ref_files:
        assert f"({name})" in index, f"{name} missing from references/README.md"

    cq_path = SKILL.parent / "references" / "code-quality-evidence.md"
    cq = cq_path.read_text(encoding="utf-8")
    cq_lower = " ".join(cq.split()).lower()
    for tool in ["gitleaks", "knip", "jscpd", "osv-scanner", "lefthook"]:
        assert tool not in cq_lower, f"tool-agnostic template must not prescribe {tool}"
    for phrase in [
        "`passed`",
        "`not run`",
        "`unavailable on PATH`",
        "`not applicable`",
        "triage candidate",
        "Hooks orchestrate checks; they do not replace them",
        "Example Evidence Record",
        "do not infer whether it is installed globally",
    ]:
        assert phrase.lower() in cq_lower, f"missing phrase in code-quality-evidence.md: {phrase}"
    assert not re.search(r"—|t_[0-9a-f]{8}|/home/|/Users/|discord\.com/channels/", cq)


def test_form_states_matrix_contract():
    skill = read_skill()[0]
    assert "`references/form-states-matrix.md`" in skill
    fs_path = SKILL.parent / "references" / "form-states-matrix.md"
    fs_text = " ".join(fs_path.read_text(encoding="utf-8").split()).lower()
    for phrase in [
        "repeat action",
        "slow response & retry",
        "conditional content preservation",
        "do **not** retain secrets",
        "on-screen keyboard",
        "browser back / forward",
        "wrapped / long label",
        "localized copy",
        "narrow & zoomed viewports",
        "illustrative creator examples, never normative standards",
        "separately from visual spacing gaps",
        "unrun",
    ]:
        assert phrase in fs_text, f"missing phrase in form-states-matrix.md: {phrase}"
    assert not re.search(r"—|t_[0-9a-f]{8}|/home/|/Users/|discord\.com/channels/", fs_text)


def test_translucent_dashboard_surface_checks():
    _, _, body = read_skill()
    step9 = " ".join(
        body[body.index("9. **Verify WCAG 2.1 AA") : body.index("10. **Check performance")].split()
    )
    for phrase in [
        "Only when a dashboard uses translucent surfaces (do not require or endorse glassmorphism)",
        "representative light, dark, patterned, and changing backdrops",
        "https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html",
        "https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html",
        "https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html",
        "backdrop blur is unsupported or unavailable",
        "prefer an opaque surface when reliable contrast cannot be maintained",
    ]:
        assert phrase in step9, f"missing phrase in step 9: {phrase}"


def test_a11y_interaction_examples_contract():
    skill = read_skill()[0]
    assert "`references/a11y-interaction-examples.md`" in skill
    path = SKILL.parent / "references" / "a11y-interaction-examples.md"
    text = " ".join(path.read_text(encoding="utf-8").split())
    for phrase in [
        "https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html",
        "https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html",
        "Level A",
        "Level AAA",
        "do not describe all animation as prohibited",
        "Normal motion",
        "Initial reduced motion",
        "Live preference change",
        "do not announce every animation frame",
        "No universal two-level depth limit or fixed 32px row rule",
        "aria-expanded",
        "aria-current",
        "untested",
    ]:
        assert phrase in text, f"missing phrase in a11y-interaction-examples.md: {phrase}"
    assert not re.search(r"—|t_[0-9a-f]{8}|/home/|/Users/|discord\.com/channels/", text)


def test_behavior_preservation_inventory_contract():
    skill = read_skill()[0]
    assert "`references/behavior-preservation-inventory.md`" in skill
    path = SKILL.parent / "references" / "behavior-preservation-inventory.md"
    text = " ".join(path.read_text(encoding="utf-8").split())
    for phrase in [
        "matching `ID`, route, viewport, and state identifiers",
        "screenshot comparison notes separately from functional outcomes",
        "`unchanged`",
        "`intentional change`",
        "`lost behavior`",
        "`unknown / unrun`",
        "`HOME-1280-NAV`",
        "`CONTACT-390-SUBMIT`",
        "Visual parity does not prove accessibility, security",
        "requires no framework-specific dependency",
    ]:
        assert phrase in text, f"missing phrase in behavior-preservation-inventory.md: {phrase}"
    assert not re.search(r"—|t_[0-9a-f]{8}|/home/|/Users/|discord\.com/channels/", text)


def test_traffic_and_billing_references_contract():
    refs_readme = (SKILL.parent / "references" / "README.md").read_text(encoding="utf-8")
    traffic = (SKILL.parent / "references" / "traffic-proof-alignment.md").read_text(encoding="utf-8")
    billing = (SKILL.parent / "references" / "billing-ux-matrix.md").read_text(encoding="utf-8")
    assert "(traffic-proof-alignment.md)" in refs_readme
    assert "(billing-ux-matrix.md)" in refs_readme
    for phrase in [
        "`supported`",
        "`unsupported`",
        "`mismatched`",
        "456d9e0d3e2d84c748bb143c6ca3d90c45e16213",
        "https://github.com/elayadesign/ai-design-skills",
        "no conversion-effectiveness study",
    ]:
        assert phrase in traffic, f"missing phrase in traffic-proof-alignment.md: {phrase}"
    for phrase in [
        "Upcoming charge",
        "Expiring or failed payment method",
        "Invoice history & download",
        "Plan change & proration confirmation",
        "Cancellation",
        "never raw PAN/CVV",
        "Keyboard",
        "not independent user research or legal compliance guidance",
    ]:
        assert phrase in billing, f"missing phrase in billing-ux-matrix.md: {phrase}"
    for content in (traffic, billing):
        assert not re.search(r"—|t_[0-9a-f]{8}|/home/|/Users/|discord\.com/channels/", content)


def test_human_review_readiness_reference_contract():
    refs_readme = (SKILL.parent / "references" / "README.md").read_text(encoding="utf-8")
    doc = (SKILL.parent / "references" / "human-review-readiness.md").read_text(encoding="utf-8")
    assert "(human-review-readiness.md)" in refs_readme
    for phrase in [
        "Part 1: Opt-In AI-Assisted Change Handoff Checkpoint (`#37`)",
        "Part 2: Optional Code-Grounded Reviewer Onboarding Exercises (`#38`)",
        "explicitly separate",
        "aligned",
        "mismatch-resolved",
        "opted-out",
        "No VibeWise installation",
        "not as a general tutoring package",
        "never invented code",
        "3e77573",
    ]:
        assert phrase in doc, f"missing phrase in human-review-readiness.md: {phrase}"
    assert not re.search(r"—|t_[0-9a-f]{8}|/home/|/Users/|discord\.com/channels/", doc)


def test_coverage_security_and_component_specimen_contract():
    refs_readme = (SKILL.parent / "references" / "README.md").read_text(encoding="utf-8")
    sec = (SKILL.parent / "references" / "coverage-led-security-review.md").read_text(encoding="utf-8")
    spec = (SKILL.parent / "references" / "component-qa-specimen.md").read_text(encoding="utf-8")
    assert "(coverage-led-security-review.md)" in refs_readme
    assert "(component-qa-specimen.md)" in refs_readme
    for phrase in [
        "`confirmed`",
        "`needs-validation`",
        "`rejected`",
        "Independent falsification",
        "OS-enforced isolation",
        "https://github.com/cloudflare/security-audit-skill",
        "not** an executable auditing tool",
    ]:
        assert phrase in sec, f"missing phrase in coverage-led-security-review.md: {phrase}"
    for phrase in [
        "`measured`",
        "`computed`",
        "`intended-token`",
        "`estimated`",
        "getBoundingClientRect()",
        "getComputedStyle(el).padding",
        "Callout",
        "https://www.threads.com/@janm_ux/post/DfP5QZ7gGDt",
        "cannot be inferred from a single screenshot",
    ]:
        assert phrase in spec, f"missing phrase in component-qa-specimen.md: {phrase}"
    for content in (sec, spec):
        assert not re.search(r"—|t_[0-9a-f]{8}|/home/|/Users/|discord\.com/channels/", content)
