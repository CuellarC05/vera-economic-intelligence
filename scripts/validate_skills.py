#!/usr/bin/env python3
"""
Simple validator for SKILL frontmatter in the skills/ folder.

Checks that each SKILL.md file contains YAML-like frontmatter with required keys.
Run from the repo root: `python skills/scripts/validate_skills.py`.
"""
import sys
from pathlib import Path
import re

REQUIRED_KEYS = [
    'name',
    'description',
    'owner',
    'tags',
    'triggers',
    'inputs',
    'outputs',
    'examples',
    'guardrails'
]


def extract_frontmatter(text: str):
    m = re.match(r"\A\s*---\s*\n(.+?)\n---\s*\n", text, re.S)
    if not m:
        return None
    return m.group(1)


def check_frontmatter_block(block: str):
    missing = []
    for key in REQUIRED_KEYS:
        # crude presence check: key: somewhere at line start
        if not re.search(rf"^\s*{re.escape(key)}\s*:\s*", block, re.M):
            missing.append(key)
    return missing


def main():
    root = Path(__file__).resolve().parents[2]
    skills_dir = root / 'skills'
    if not skills_dir.exists():
        print(f"Skills directory not found at {skills_dir}")
        return 2

    files = list(skills_dir.rglob('*.SKILL.md')) + list(skills_dir.rglob('SKILL_TEMPLATE.md'))
    if not files:
        print('No SKILL files found (patterns: *.SKILL.md, SKILL_TEMPLATE.md)')
        return 1

    total = 0
    failed = 0
    for f in sorted(files):
        total += 1
        text = f.read_text(encoding='utf-8')
        block = extract_frontmatter(text)
        if not block:
            print(f"[ERROR] {f.relative_to(root)}: missing YAML frontmatter block (--- ... ---)")
            failed += 1
            continue
        missing = check_frontmatter_block(block)
        if missing:
            print(f"[WARN] {f.relative_to(root)}: missing keys: {', '.join(missing)}")
            failed += 1
        else:
            print(f"[OK]   {f.relative_to(root)}")

    print(f"\nChecked {total} files; {failed} had issues.")
    return (1 if failed else 0)


if __name__ == '__main__':
    code = main()
    sys.exit(code)
