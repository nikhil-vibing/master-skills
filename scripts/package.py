#!/usr/bin/env python3
"""Package skills as .skill files for uploading to claude.ai.

A .skill file is a zip archive whose root folder is the skill itself
(<skill-name>/SKILL.md plus any references, scripts and assets). Skills without
their own LICENSE get a copy of the repository's MIT LICENSE.

Usage:
    python scripts/package.py                 # every skill
    python scripts/package.py copywriter master
Output goes to dist/.
"""
from __future__ import annotations

import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
DIST = ROOT / "dist"
SKIP_NAMES = {".DS_Store", "Thumbs.db", "__pycache__", "node_modules"}
SKIP_SUFFIXES = {".pyc"}


def find_skills() -> dict[str, Path]:
    return {p.parent.name: p.parent for p in sorted(SKILLS_DIR.glob("*/*/SKILL.md"))}


def package(skill_dir: Path) -> Path:
    DIST.mkdir(exist_ok=True)
    out = DIST / f"{skill_dir.name}.skill"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(skill_dir.rglob("*")):
            rel = path.relative_to(skill_dir)
            if any(part in SKIP_NAMES for part in rel.parts) or path.suffix in SKIP_SUFFIXES:
                continue
            if path.is_file():
                zf.write(path, Path(skill_dir.name) / rel)
        if not (skill_dir / "LICENSE").is_file():
            # MIT asks for the notice to travel with every copy, including a single packaged skill.
            zf.write(ROOT / "LICENSE", Path(skill_dir.name) / "LICENSE")
    return out


def main() -> int:
    skills = find_skills()
    wanted = sys.argv[1:] or list(skills)
    unknown = [n for n in wanted if n not in skills]
    if unknown:
        print(f"Unknown skill(s): {', '.join(unknown)}")
        return 1
    if not sys.argv[1:] and DIST.is_dir():
        for old in DIST.glob("*.skill"):
            old.unlink()  # a full rebuild drops files for skills that no longer exist
    for name in wanted:
        out = package(skills[name])
        print(f"{out.relative_to(ROOT)}  ({out.stat().st_size // 1024} KB)")
    print(f"\nPackaged {len(wanted)} skill(s) into {DIST.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
