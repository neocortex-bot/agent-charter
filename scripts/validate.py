#!/usr/bin/env python3
"""Validasi dokumen charter: berkas wajib ada, tautan internal valid, tidak ada rahasia."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = [
    "AGENTS.md", "CLAUDE.md", "README.md",
    "docs/01-prinsip.md", "docs/02-peran-dan-wewenang.md", "docs/03-alur-kerja.md",
    "docs/04-pr-dan-merge.md", "docs/05-keamanan.md", "docs/06-verifikasi.md",
    "docs/07-arsitektur-anti-spaghetti.md", "docs/08-komunikasi-antar-agent.md",
    "docs/09-rilis-dan-ota.md", "docs/10-glosarium.md", "docs/11-adopsi.md",
    "docs/12-permukaan-dan-adapter.md",
    "docs/13-review-eksternal.md",
]
SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"-----BEGIN (RSA |EC )?PRIVATE KEY-----"),
]
LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")

errors = []
for rel in REQUIRED:
    if not (ROOT / rel).exists():
        errors.append(f"missing required file: {rel}")

for path in ROOT.rglob("*.md"):
    text = path.read_text(encoding="utf-8")
    for m in SECRET_PATTERNS:
        if m.search(text):
            errors.append(f"secret-like pattern in {path.relative_to(ROOT)}")
    for target in LINK.findall(text):
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        target = target.split("#")[0]
        if target and not (path.parent / target).exists():
            errors.append(f"broken link in {path.relative_to(ROOT)}: {target}")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"ok: {len(REQUIRED)} required files present, links and secrets clean")
