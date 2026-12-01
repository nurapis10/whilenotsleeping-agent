#!/usr/bin/env python3
"""Validator struktur repo agent whilenotsleeping.

Jalankan: python3 scripts/validate.py
Exit 0 = lolos. Placeholder {{...}} di knowledge/notion-schema.md dilaporkan
sebagai PENDING (bukan gagal) karena baru diisi setelah setup Notion.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

AGENTS = [
    "prospector", "researcher", "ig-auditor", "outreach-writer",
    "strategist", "deck-builder", "pricing-analyst", "delivery-kpi",
]
SKILLS = [
    "prospect-scoring", "content-gap-audit", "outreach-sequence",
    "marketing-plan", "pricing-model", "kpi-report", "pipeline-ops",
]
SCHEDULES = ["morning-run", "weekly-review", "ig-check"]
KNOWLEDGE = [
    "brand", "services", "icp-sport", "portfolio", "rate-card",
    "sources", "notion-schema", "deck-general",
]
CLAUDE_SECTIONS = [
    "## Siapa kita", "## Loop kerja", "## Guardrails", "## Tim spesialis",
    "## Tahap pipeline",
]
FORBIDDEN = re.compile(r"\b(TODO|TBD|FIXME|lorem ipsum)\b", re.I)

errors: list[str] = []
pending: list[str] = []


def frontmatter(path: pathlib.Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{path.relative_to(ROOT)}: frontmatter YAML tidak ada")
        return {}
    data = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            data[k.strip()] = v.strip()
    return data


def need(path: pathlib.Path) -> bool:
    if not path.exists():
        errors.append(f"hilang: {path.relative_to(ROOT)}")
        return False
    return True


def check_text(path: pathlib.Path) -> str:
    text = path.read_text(encoding="utf-8")
    if FORBIDDEN.search(text):
        errors.append(f"{path.relative_to(ROOT)}: ada kata terlarang (TODO/TBD/FIXME)")
    if len(text.strip()) < 200:
        errors.append(f"{path.relative_to(ROOT)}: isinya terlalu tipis")
    return text


# CLAUDE.md
p = ROOT / "CLAUDE.md"
if need(p):
    t = check_text(p)
    for s in CLAUDE_SECTIONS:
        if s not in t:
            errors.append(f"CLAUDE.md: section '{s}' tidak ada")

# knowledge
for k in KNOWLEDGE:
    p = ROOT / "knowledge" / f"{k}.md"
    if need(p):
        t = check_text(p)
        for ph in re.findall(r"\{\{[A-Z_]+\}\}", t):
            pending.append(f"knowledge/{k}.md: {ph}")

# agents
for a in AGENTS:
    p = ROOT / ".claude" / "agents" / f"{a}.md"
    if need(p):
        t = check_text(p)
        fm = frontmatter(p)
        if fm.get("name") != a:
            errors.append(f"agents/{a}.md: name harus '{a}'")
        if len(fm.get("description", "")) < 60:
            errors.append(f"agents/{a}.md: description terlalu pendek untuk router")
        if not fm.get("tools") and "## Akses alat" not in t:
            errors.append(f"agents/{a}.md: tools allowlist wajib diisi (atau jelaskan di '## Akses alat')")
        if "## Output" not in t:
            errors.append(f"agents/{a}.md: tidak ada section '## Output' (output contract)")
        if "## Batasan" not in t:
            errors.append(f"agents/{a}.md: tidak ada section '## Batasan'")

# skills
for s in SKILLS:
    p = ROOT / ".claude" / "skills" / s / "SKILL.md"
    if need(p):
        check_text(p)
        fm = frontmatter(p)
        if fm.get("name") != s:
            errors.append(f"skills/{s}: name harus '{s}'")
        if len(fm.get("description", "")) < 40:
            errors.append(f"skills/{s}: description terlalu pendek")

# schedules
for s in SCHEDULES:
    p = ROOT / "schedules" / f"{s}.md"
    if need(p):
        t = check_text(p)
        if "WIB" not in t:
            errors.append(f"schedules/{s}.md: wajib menyebut jam WIB")
        if s != "ig-check" and "git push origin main" not in t:
            errors.append(f"schedules/{s}.md: wajib instruksi 'git push origin main'")
        if "Agent Log" not in t:
            errors.append(f"schedules/{s}.md: wajib menulis ke Agent Log")

need(ROOT / "README.md")
need(ROOT / "playbook" / "learnings.md")

for line in pending:
    print("PENDING", line)
for line in errors:
    print("FAIL", line)
if errors:
    print(f"\n{len(errors)} masalah.")
    sys.exit(1)
print("\nOK — struktur lolos." + (f" ({len(pending)} placeholder menunggu setup)" if pending else ""))
