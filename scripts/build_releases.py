#!/usr/bin/env python3
"""
Generic multi-skill validator and deterministic release packager for simplyakm/india-tax.

Validates every skill under skills/<slug>/:
  - Strict Antigravity v1 plugin.json schema compliance
  - Paired guides/<slug>/README.md exists for every skill
  - SKILL.md size (< 15 KB / < 400 lines), portable YAML frontmatter, matching slug
  - Anti-timidity check on Sentence 1 (forbids negative Token-0 identity stacking)
  - Pure plain-text Markdown skill bundle (ZERO scripts, binaries, README.md, dotfiles)
  - Zero copied Government PDF/FAQ dumps or pointers to removed dumps
  - Every reference file < 32 KB / < 600 lines (single-read safe)
  - Zero private company/vendor/publisher names or ICAI/copyright wording traps

Builds clean deterministic release artifacts under dist/:
  For every skills/<slug>/:
    - <slug>-skill.zip            (universal Agent Skill ZIP: <slug>/SKILL.md + <slug>/references/*.md)
    - <slug>-prompt.md            (single all-in-one Markdown file for any browser AI: human notice + SKILL.md + all references + Turn-1 trigger)
  Plus shared:
    - SHA256SUMS.txt
"""

from __future__ import annotations

import hashlib
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_ROOT = ROOT / "skills"
GUIDES_ROOT = ROOT / "guides"
PLUGIN_JSON = ROOT / "plugin.json"
DIST_DIR = ROOT / "dist"

MAX_SKILL_BYTES = 15_000
MAX_SKILL_LINES = 400
MAX_REF_BYTES = 32_000
MAX_REF_LINES = 600

# Private company / vendor / publisher names that MUST NOT appear inside skills/
FORBIDDEN_IN_SKILL = [
    r"\bGoogle\b",
    r"\bAntigravity\b",
    r"\bGemini\b",
    r"\bChatGPT\b",
    r"\bOpenAI\b",
    r"\bAnthropic\b",
    r"\bClaude\b",
    r"\bRazorpay\b",
    r"\bMorgan Stanley\b",
    r"\bCharles Schwab\b",
    r"\bE\*?TRADE\b",
    r"\bFidelity\b",
    r"\bComputershare\b",
    r"\bVanguard\b",
    r"\bRobinhood\b",
    r"\bIBKR\b",
    r"\bDeel\b",
    r"\bRippling\b",
    r"\bBinance\b",
    r"\bKuCoin\b",
    r"\bBybit\b",
    r"\bCoinDCX\b",
    r"\bPayPal\b",
    r"\bTaxmann\b",
    r"\bZerodha\b",
    r"\bGroww\b",
    r"\bUpstox\b",
    r"\bAngel One\b",
    r"\bICICI Direct\b",
    r"\bHDFC Securities\b",
    r"\bMFCentral\b",
    r"\bCAMS\b",
    r"\bKFintech\b",
    r"\bClearTax\b",
    r"\bQuicko\b",
    r"\bTax2Win\b",
    r"\bKoinX\b",
    r"\bWazirX\b",
    r"\bCoinSwitch\b",
    r"\bINDmoney\b",
    r"\bCarta\b",
    r"\bShareworks\b",
]

# Private employer/broker/crypto/publisher names that MUST NOT appear in guides/
FORBIDDEN_IN_GUIDE = [
    r"\bRazorpay\b",
    r"\bMorgan Stanley\b",
    r"\bCharles Schwab\b",
    r"\bE\*?TRADE\b",
    r"\bFidelity\b",
    r"\bComputershare\b",
    r"\bVanguard\b",
    r"\bRobinhood\b",
    r"\bIBKR\b",
    r"\bDeel\b",
    r"\bRippling\b",
    r"\bBinance\b",
    r"\bKuCoin\b",
    r"\bBybit\b",
    r"\bCoinDCX\b",
    r"\bPayPal\b",
    r"\bTaxmann\b",
    r"\bZerodha\b",
    r"\bGroww\b",
    r"\bUpstox\b",
    r"\bAngel One\b",
    r"\bICICI Direct\b",
    r"\bHDFC Securities\b",
    r"\bMFCentral\b",
    r"\bCAMS\b",
    r"\bKFintech\b",
    r"\bClearTax\b",
    r"\bQuicko\b",
    r"\bTax2Win\b",
    r"\bKoinX\b",
    r"\bWazirX\b",
    r"\bCoinSwitch\b",
    r"\bINDmoney\b",
    r"\bCarta\b",
    r"\bShareworks\b",
]

# ICAI / Advocates Act / Copyright wording traps that MUST NOT appear in skills/
FORBIDDEN_LEGAL_IN_SKILL = [
    r"Chartered Accountant style",
    r"\baudit_state\.md\b",
    r"\bAudit State Snapshot\b",
    r"practitioner rule summaries",
    r"Practitioner warning:",
    r"giving any filing advice",
    r"reproduced verbatim",
]

# Removed Government text dumps — MUST NOT exist in skills/ or be referenced
FORBIDDEN_GOV_DUMPS = [
    r"notification-114-2026-rules\.md",
    r"fast-ds-faqs-q[0-9]{2}-q[0-9]{2}\.md",
    r"itns-289-payment-faqs\.md",
    r"cbdt-official-references\.md",
]

# Anti-timidity guardrail on Sentence 1 of SKILL.md (prevents Token-0 refusal drift)
FORBIDDEN_IN_SENTENCE_ONE = [
    r"\bnot a Chartered Accountant\b",
    r"\bnot a CA\b",
    r"\bcannot give\b",
]

PREFERRED_REF_ORDER = [
    "legal-notice-and-disclaimer.md",
    "canonical-rates-and-errata.md",
    "official-sources-and-faq-index.md",
    "rules-tax-bma-fastds.md",
    "rules-fema-crossborder.md",
    "official-sources-and-runtime-rules.md",
    "rules-audit-gate-and-core.md",
    "rules-capital-gains-property-vda.md",
    "rules-business-fo-losses-revision.md",
    "rules-foreign-income-and-assets.md",
]

FIXED_ZIP_TIME = (2026, 12, 30, 0, 0, 0)


def fail(msg: str) -> None:
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(1)


def validate_plugin_json() -> None:
    if not PLUGIN_JSON.exists():
        fail("Missing plugin.json at repo root")
    data = json.loads(PLUGIN_JSON.read_text(encoding="utf-8"))
    allowed_keys = {
        "$schema",
        "name",
        "displayName",
        "version",
        "disabled",
        "logo",
        "suggestedPrompts",
        "skills",
        "author",
        "homepage",
        "repository",
        "license",
        "keywords",
        "extensions",
        "description",
    }
    extra = set(data.keys()) - allowed_keys
    if extra:
        fail(f"plugin.json has disallowed keys: {sorted(extra)}")
    name = data.get("name", "")
    if not re.fullmatch(r"^[a-z0-9]+(-[a-z0-9]+)*$", name):
        fail(f"plugin.json name is not kebab-case: {name!r}")
    prompts = data.get("suggestedPrompts", [])
    if len(prompts) > 3:
        fail(f"plugin.json suggestedPrompts exceeds maxItems (3): {len(prompts)}")
    display = data.get("displayName", "")
    for bad_prefix in ("Antigravity", "Gemini", "Claude", "Cursor"):
        if display.startswith(bad_prefix):
            fail(f"plugin.json displayName must not start with {bad_prefix!r}")
    print(f"OK plugin.json valid (name={name}, version={data.get('version')})")


def discover_skills() -> list[Path]:
    if not SKILLS_ROOT.exists():
        fail("Missing skills/ directory")
    skills = sorted(p for p in SKILLS_ROOT.iterdir() if p.is_dir() and not p.name.startswith("."))
    if not skills:
        fail("No skill directories found under skills/")
    return skills


def validate_skill(skill_dir: Path) -> tuple[str, list[Path], Path]:
    slug = skill_dir.name
    if not re.fullmatch(r"^[a-z0-9]+(-[a-z0-9]+)*$", slug):
        fail(f"Skill folder name is not kebab-case: {slug!r}")

    guide_path = GUIDES_ROOT / slug / "README.md"
    if not guide_path.exists():
        fail(f"Missing paired guide README for skill {slug!r}: {guide_path.relative_to(ROOT)}")

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        fail(f"Missing {skill_md.relative_to(ROOT)}")

    all_files = sorted(p for p in skill_dir.rglob("*") if p.is_file())
    for p in all_files:
        rel = p.relative_to(skill_dir)
        if any(part.startswith(".") for part in rel.parts):
            fail(f"Dotfile found in skill dir: {skill_dir.name}/{rel}")
        if p.name.lower() == "readme.md":
            fail(f"README.md must NOT live inside skills/: {skill_dir.name}/{rel}")
        if p.suffix.lower() != ".md":
            fail(f"Non-Markdown file found in pure-Markdown skill bundle: {skill_dir.name}/{rel}")
        for gov_pat in FORBIDDEN_GOV_DUMPS:
            if re.search(gov_pat, p.name, flags=re.IGNORECASE):
                fail(f"Forbidden copied Government file found in skill bundle: {p.relative_to(ROOT)}")

    text = skill_md.read_text(encoding="utf-8")
    raw_bytes = len(text.encode("utf-8"))
    lines = text.splitlines()
    if raw_bytes > MAX_SKILL_BYTES:
        fail(f"{skill_md.relative_to(ROOT)} is {raw_bytes} bytes (limit {MAX_SKILL_BYTES})")
    if len(lines) > MAX_SKILL_LINES:
        fail(f"{skill_md.relative_to(ROOT)} is {len(lines)} lines (limit {MAX_SKILL_LINES})")

    if not text.startswith("---\n"):
        fail(f"{skill_md.relative_to(ROOT)} must begin with YAML frontmatter")
    end_fm = text.find("\n---\n", 4)
    if end_fm == -1:
        fail(f"{skill_md.relative_to(ROOT)} missing closing YAML frontmatter delimiter")
    fm = text[4:end_fm]
    if not re.search(rf"^name:\s*{re.escape(slug)}\s*$", fm, flags=re.MULTILINE):
        fail(f"{skill_md.relative_to(ROOT)} frontmatter must declare 'name: {slug}'")
    if "description:" not in fm:
        fail(f"{skill_md.relative_to(ROOT)} frontmatter missing 'description:'")
    ver_match = re.search(r"^metadata:\s*\n(?:\s+[a-zA-Z0-9_-]+:.*\n)*?\s+version:\s*\"?(\d+\.\d+\.\d+)\"?\s*$", fm, flags=re.MULTILINE)
    if not ver_match:
        fail(f"{skill_md.relative_to(ROOT)} frontmatter must declare spec-compliant 'metadata:\\n  version: \"X.Y.Z\"'")
    skill_version = ver_match.group(1)

    # Anti-timidity check on first persona paragraph after YAML frontmatter
    body_lines = [ln.strip() for ln in text[end_fm + 5 :].splitlines() if ln.strip()]
    persona_line = next((ln for ln in body_lines if not ln.startswith("*Notice")), "")
    for pat in FORBIDDEN_IN_SENTENCE_ONE:
        if re.search(pat, persona_line, flags=re.IGNORECASE):
            fail(f"Anti-timidity check failed: Sentence 1 of {skill_md.relative_to(ROOT)} matched {pat!r}")

    if "\u2014" in text or "\u2013" in text:
        fail(f"Em or en dash found in {skill_md.relative_to(ROOT)} (prevents LLM style mirroring)")
    if ";" in text:
        fail(f"Semicolon (;) found in {skill_md.relative_to(ROOT)} (prevents LLM style mirroring)")

    print(f"OK {skill_md.relative_to(ROOT)} (v{skill_version}, {raw_bytes} bytes, {len(lines)} lines)")

    for p in all_files:
        content = p.read_text(encoding="utf-8")
        if p != skill_md:
            b = len(content.encode("utf-8"))
            ln = len(content.splitlines())
            if b > MAX_REF_BYTES:
                fail(f"{p.relative_to(ROOT)} is {b} bytes (limit {MAX_REF_BYTES})")
            if ln > MAX_REF_LINES:
                fail(f"{p.relative_to(ROOT)} is {ln} lines (limit {MAX_REF_LINES})")
            if "\u2014" in content or "\u2013" in content:
                fail(f"Em or en dash found in {p.relative_to(ROOT)} (prevents LLM style mirroring)")
            if ";" in content:
                fail(f"Semicolon (;) found in {p.relative_to(ROOT)} (prevents LLM style mirroring)")
            if p.name == "legal-notice-and-disclaimer.md":
                validate_human_doc_style(p)
            if slug == "fastds" and re.search(r"SKILL\.md`?\s+Sec\s+2\b|per\s+Sec\s+2\b", content):
                fail(f"Stale 'Sec 2' verification cross-ref found in {p.relative_to(ROOT)} (should be SKILL.md Sec 3)")
            if p.name in ("official-sources-and-runtime-rules.md", "official-sources-and-faq-index.md"):
                offers = re.findall(r"##\s+\d+\..*\(Opt-In Offer #(\d+)", content)
                if len(offers) != len(set(offers)):
                    fail(f"Duplicate Opt-In Offer number in {p.relative_to(ROOT)}: {offers}")
            if slug == "itr":
                if re.search(r"\bRule\s+1\.5\b|\bRule\s+4\.2\b", content):
                    fail(f"Stale 'Rule 1.5 / 4.2' cross-ref found in {p.relative_to(ROOT)}")
                if re.search(r"\bForm\s+16\b|\bForm\s+67\b|\bITR-[1-7]\b|\b143\(1\)", content):
                    fail(f"Hardcoded Act-specific form or section number found in /itr reference: {p.relative_to(ROOT)}")
            print(f"OK {p.relative_to(ROOT)} ({b} bytes, {ln} lines)")

        for pattern in FORBIDDEN_IN_SKILL:
            if re.search(pattern, content, flags=re.IGNORECASE):
                fail(f"Forbidden company/vendor pattern {pattern!r} found in {p.relative_to(ROOT)}")
        for pattern in FORBIDDEN_LEGAL_IN_SKILL:
            if re.search(pattern, content, flags=re.IGNORECASE):
                fail(f"Forbidden legal/copyright wording {pattern!r} found in {p.relative_to(ROOT)}")
        for pattern in FORBIDDEN_GOV_DUMPS:
            if re.search(pattern, content, flags=re.IGNORECASE):
                fail(f"Stale/forbidden Government dump pointer {pattern!r} found in {p.relative_to(ROOT)}")
        if slug == "itr" and re.search(r"\bfastds\b|fast-ds|itns\s*289|114/2026|169/2026", content, flags=re.IGNORECASE):
            fail(f"Standalone /itr skill must not reference /fastds: {p.relative_to(ROOT)}")

    guide_text = guide_path.read_text(encoding="utf-8")
    for pattern in FORBIDDEN_IN_GUIDE:
        if re.search(pattern, guide_text, flags=re.IGNORECASE):
            fail(f"Forbidden company/publisher pattern {pattern!r} found in {guide_path.relative_to(ROOT)}")
    for pattern in FORBIDDEN_GOV_DUMPS:
        if re.search(pattern, guide_text, flags=re.IGNORECASE):
            fail(f"Stale/forbidden Government dump pointer {pattern!r} found in {guide_path.relative_to(ROOT)}")
    if slug == "itr" and re.search(r"\bfastds\b|fast-ds|itns\s*289|114/2026|169/2026", guide_text, flags=re.IGNORECASE):
        fail(f"Standalone /itr guide must not reference /fastds: {guide_path.relative_to(ROOT)}")

    print(f"OK [{slug}] company-name, copyright, zero-gov-dump & anti-timidity scans clean")
    return slug, all_files, guide_path


def write_deterministic_zip(dest: Path, skill_dir: Path, files: list[Path], prefix: str) -> None:
    with zipfile.ZipFile(dest, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for f in files:
            rel = f.relative_to(skill_dir).as_posix()
            arcname = f"{prefix}{rel}"
            zi = zipfile.ZipInfo(arcname, date_time=FIXED_ZIP_TIME)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            zf.writestr(zi, f.read_bytes())


def extract_guide_title(guide_path: Path, fallback: str) -> str:
    for line in guide_path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def validate_human_doc_style(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    if "\u2014" in text or "\u2013" in text:
        fail(f"Em or en dash found in human-facing doc {path.relative_to(ROOT)}")
    if ";" in text:
        fail(f"Semicolon (;) found in human-facing doc {path.relative_to(ROOT)}")


def validate_root_docs() -> None:
    for name in ("README.md", "NOTICE.md", "SECURITY.md"):
        p = ROOT / name
        if not p.exists():
            fail(f"Missing required root doc: {name}")
        validate_human_doc_style(p)
        text = p.read_text(encoding="utf-8")
        for pattern in FORBIDDEN_IN_GUIDE:
            if re.search(pattern, text, flags=re.IGNORECASE):
                fail(f"Forbidden company/publisher pattern {pattern!r} found in {name}")
        for pattern in FORBIDDEN_GOV_DUMPS:
            if re.search(pattern, text, flags=re.IGNORECASE):
                fail(f"Stale/forbidden Government dump pointer {pattern!r} found in {name}")
    print("OK root docs (README.md, NOTICE.md, SECURITY.md) style & brand scans clean")


def build_all_in_one_prompt(slug: str, skill_dir: Path, guide_path: Path) -> Path:
    skill_text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    end_fm = skill_text.find("\n---\n", 4)
    fm = skill_text[4:end_fm]
    ver_match = re.search(r"^metadata:\s*\n(?:\s+[a-zA-Z0-9_-]+:.*\n)*?\s+version:\s*\"?(\d+\.\d+\.\d+)\"?\s*$", fm, flags=re.MULTILINE)
    skill_version = ver_match.group(1) if ver_match else "unknown"
    body = skill_text[end_fm + 5 :].strip()
    # Strip leading passive notice line from LLM body (full legal notice is above the fence and bundled below)
    body_lines = body.splitlines()
    if body_lines and body_lines[0].startswith("*Notice & license:"):
        body = "\n".join(body_lines[1:]).lstrip()

    refs_dir = skill_dir / "references"
    ref_files = sorted(p for p in refs_dir.glob("*.md") if p.is_file()) if refs_dir.exists() else []
    ordered: list[Path] = []
    by_name = {p.name: p for p in ref_files}
    for pref in PREFERRED_REF_ORDER:
        if pref in by_name:
            ordered.append(by_name.pop(pref))
    ordered.extend(by_name[k] for k in sorted(by_name))

    title = extract_guide_title(guide_path, f"{slug} Compliance Self-Review Prompt")
    if slug == "fastds":
        scope_line = (
            "> - **Non-audit individuals only:** Do NOT use for companies, LLPs, firms, trusts/NPOs, societies, AOPs/BOIs, HUFs, "
            "any partner (working or sleeping) or covered community-of-property spouse of such a partner in an audited/TP firm, "
            "or any tax/TP/AMT/statutory audit or >10% foreign-company ODI APR case (`Sec 44AB`/`Sec 63`/`Sec 92E`/`Sec 172`).\n"
        )
        verify_line = (
            "> - **Preparation companion only, not a replacement for a CA or Advocate (working papers only, not professional advice):** Instructs the AI never to create ITR JSON/XML or FAST-DS Form 1 upload files, "
            "automate portals, represent you or draft IT/BMA/FEMA/ED notice replies, appeal pleadings, legal opinions, or RBI compounding petitions, "
            "or give buy/sell/hold or security/ETF/fund advice. Any optional draft Schedule FA CSV working sheet or portal walkthrough is strictly an uncertified guide "
            "to inspect, complete any masked placeholders offline if redacted, and verify before acting. AI is not a tax or legal expert and can make mistakes. Verify every figure, citation, "
            "skip decision, and irreversible filing (`FAST-DS Form 1` / `ITNS 289`) with a qualified CA or Advocate before filing, paying, or skipping any deadline.\n"
        )
        source_line = (
            "> - **Original MIT-licensed Markdown checklists:** Zero copied government PDFs, bundled scripts, or binaries. "
            "Always verify the latest rules and rates live on official `.gov.in` portals, `rbi.org.in`, `fbil.org.in`, and `sbi.co.in` (or AD bank FX / employer payroll FX sheets).\n\n"
        )
    else:
        scope_line = (
            "> - **Non-audit individuals only:** Do NOT use for companies, LLPs, firms, trusts/NPOs, societies, AOPs/BOIs, HUFs, "
            "any partner (working or sleeping) or covered community-of-property spouse of such a partner in an audited/TP firm, "
            "active statutory scrutiny, assessment, reassessment, BMA, FEMA, or ED notices, "
            "or any statutory/tax/TP/AMT/special audit or >10% foreign-company ODI APR case.\n"
        )
        verify_line = (
            "> - **Preparation companion only, not a replacement for a CA, tax practitioner, or Advocate (working papers only, not professional advice):** Instructs the AI never to create ITR JSON/XML, automate "
            "portals, call a return approved or ready to submit, draft notice replies, appeals, legal opinions, or "
            "compounding petitions, or give buy/sell/hold or security/ELSS/ETF/fund advice. Any optional draft Schedule FA CSV "
            "working sheet or portal walkthrough is strictly an uncertified guide to inspect, complete any masked placeholders offline if redacted, and verify before acting. "
            "AI is not a tax expert and can make mistakes. Verify every figure, rule, skip decision, and filing directly on the official Income Tax portal/utility and with a qualified CA, tax practitioner, or Advocate before filing, paying, or skipping any deadline.\n"
        )
        source_line = (
            "> - **Original MIT-licensed Markdown checklists:** Zero copied government PDFs, bundled scripts, or binaries. "
            "Always verify the latest rules, rates, and guidance live on official `.gov.in` portals, `rbi.org.in`, `fbil.org.in`, `sbi.co.in`, and `icai.org` (F&O/business turnover only).\n\n"
        )
    human_header = (
        f"# {title} (All-in-One Browser AI File - Skill v{skill_version})\n\n"
        "> **READ BEFORE USE (Human Notice):**\n"
        "> - **How to use:** Open a fresh temporary/private chat (Reasoning/Thinking model, web search on, and code execution on if available), **attach this single file** (do not copy-paste it, rename to "
        f"`{slug}-prompt.txt` if `.md` uploads are rejected), and send: `Follow the attached file and start.`\n"
        "> - **Free personal project (INR 0) under MIT License (AS IS):** Not affiliated with ITD, CBDT, RBI, SEBI, or ICAI. "
        "The author is not a Chartered Accountant (CA), Advocate, TRP, ERI, or SEBI-registered IA or RA.\n"
        + scope_line
        + verify_line
        + "> - **Use your data with caution:** This repo collects zero data, but the AI app you use sees whatever you upload (consumer defaults may keep or train on chats unless you turn off history/training or use a temporary chat, and AI chats carry no legal privilege in India). Mask sensitive IDs or passwords if preferred, and never upload edited copies or AI scratch files to `incometax.gov.in`.\n"
        + source_line
        + "=== AI INSTRUCTIONS START BELOW THIS LINE ===\n\n"
    )
    if "\u2014" in human_header or "\u2013" in human_header or ";" in human_header:
        fail(f"Human header in {slug}-prompt.md contains an em/en dash or semicolon")

    parts = [human_header + body]
    if ordered:
        parts.append(
            f"\n\n=== BUNDLED REFERENCE FILES (ALL {len(ordered)} INCLUDED BELOW - NO EXTERNAL GITHUB FETCH NEEDED) ==="
        )
        for p in ordered:
            parts.append(f"\n\n<!-- FILE: references/{p.name} -->\n\n" + p.read_text(encoding="utf-8").strip())

    end_marker = f"END OF {slug.upper()}-PROMPT.MD: ALL {len(ordered)} BUNDLED REFERENCES PRESENT"
    if slug == "fastds":
        start_step = (
            "Otherwise check for a pasted Saved Progress Note (or existing local progress file) to offer Resume vs Start Fresh, "
            "run Sec 3.0 Date Gate (FAST-DS Form 1 extended to 31 Jan 2027 per CBDT Notif. 169/2026, AY 2026-27 belated/free revised ITR cutoff 31 Dec 2026), "
            "and start Turn 1 by asking ONLY Check 1, strictly one question at a time (end normal Turn-1 intake with the short 1-line companion note, or the full Mode 3 footer on any stop/error).\n"
        )
    else:
        start_step = (
            "Otherwise check for a pasted Saved Progress Note (or existing local progress file) to offer Resume vs Start Fresh, "
            "and start Turn 1 by asking ONLY Check 1, strictly one question at a time (end normal Turn-1 intake with the short 1-line companion note, or the full Mode 3 footer on any stop/error).\n"
        )
    parts.append(
        f"\n\n<!-- {end_marker} -->\n\n"
        "=== START NOW ===\n"
        f"First verify internally that the end marker `{end_marker}` and all {len(ordered)} bundled reference sections above are readable. "
        f"If this file was truncated or any reference section is unreadable, STOP immediately, explain clearly to the user which part was cut off, ask them to re-attach (do not copy-paste) `{slug}-prompt.md` (or rename it to `{slug}-prompt.txt`) from https://github.com/simplyakm/india-tax/releases/latest, or if this chat still cuts off long files, install `{slug}-skill.zip` in Skills/Plugins settings and start a fresh chat with `/{slug}` (and end with the exact full Mode 3 verification footer). "
        + start_step
    )
    out = DIST_DIR / f"{slug}-prompt.md"
    out.write_text("".join(parts), encoding="utf-8")
    return out


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def main() -> None:
    validate_plugin_json()
    validate_root_docs()
    skills = discover_skills()

    if DIST_DIR.exists():
        shutil.rmtree(DIST_DIR)
    DIST_DIR.mkdir()

    artifacts: list[Path] = []
    for skill_dir in skills:
        slug, skill_files, guide_path = validate_skill(skill_dir)
        validate_human_doc_style(guide_path)
        skill_zip = DIST_DIR / f"{slug}-skill.zip"
        write_deterministic_zip(skill_zip, skill_dir, skill_files, prefix=f"{slug}/")
        artifacts.append(skill_zip)

        all_in_one = build_all_in_one_prompt(slug, skill_dir, guide_path)
        artifacts.append(all_in_one)

    checksum_lines = [f"{sha256_file(a)}  {a.name}" for a in artifacts]
    checksums = DIST_DIR / "SHA256SUMS.txt"
    checksums.write_text("\n".join(checksum_lines) + "\n", encoding="utf-8")

    print("\nBuilt release artifacts in dist/:")
    for a in [*artifacts, checksums]:
        print(f"  - {a.name} ({a.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
