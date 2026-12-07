#!/usr/bin/env python3
"""Validate every skill in this repository.

Checks each skills/<category>/<skill>/SKILL.md against the Agent Skills format
(the same limits claude.ai enforces on upload) and against this repo's own rules:
licence and author metadata, category placement, marketplace listing and README
links.

Usage:
    pip install pyyaml
    python scripts/validate.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is required: pip install pyyaml")

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"
ROOT_README = ROOT / "README.md"

ALLOWED_KEYS = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
JUNK_NAMES = {".DS_Store", "Thumbs.db", "__pycache__"}
JUNK_SUFFIXES = {".pyc"}


def read_frontmatter(skill_md: Path):
    text = skill_md.read_text(encoding="utf-8")
    match = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.DOTALL)
    if not match:
        raise ValueError("SKILL.md must start with a YAML frontmatter block between '---' lines")
    try:
        data = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        raise ValueError(f"frontmatter is not valid YAML: {exc}".replace("\n", " ")) from None
    if not isinstance(data, dict):
        raise ValueError("frontmatter must be a YAML mapping")
    return data


def check_skill(skill_dir: Path, category: str, category_title: str | None) -> list[str]:
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return ["missing SKILL.md"]

    nested = [p for p in skill_dir.rglob("SKILL.md") if p != skill_md and "__pycache__" not in p.parts]
    if nested:
        errors.append(f"only one SKILL.md is allowed per skill; also found {[str(p.relative_to(skill_dir)) for p in nested]}")

    for path in skill_dir.rglob("*"):
        if path.name in JUNK_NAMES or path.suffix in JUNK_SUFFIXES:
            errors.append(f"remove junk file {path.relative_to(skill_dir)}")

    try:
        fm = read_frontmatter(skill_md)
    except ValueError as exc:
        return errors + [str(exc)]

    unexpected = set(fm) - ALLOWED_KEYS
    if unexpected:
        errors.append(f"unexpected frontmatter keys {sorted(unexpected)}; allowed: {sorted(ALLOWED_KEYS)}")

    name = fm.get("name")
    if not isinstance(name, str) or not name.strip():
        errors.append("'name' is required")
    else:
        if not NAME_RE.match(name) or len(name) > 64:
            errors.append(f"name '{name}' must be kebab-case, at most 64 characters")
        if name != skill_dir.name:
            errors.append(f"name '{name}' must match its folder name '{skill_dir.name}'")

    desc = fm.get("description")
    if not isinstance(desc, str) or not desc.strip():
        errors.append("'description' is required")
    else:
        if len(desc.strip()) > 1024:
            errors.append(f"description is {len(desc.strip())} characters; the limit is 1024")
        if "<" in desc or ">" in desc:
            errors.append("description cannot contain angle brackets (< or >)")

    compat = fm.get("compatibility")
    if compat is not None and (not isinstance(compat, str) or len(compat) > 500):
        errors.append("'compatibility' must be a string of at most 500 characters")

    lic = fm.get("license")
    if not isinstance(lic, str) or not lic.strip():
        errors.append("'license' is required (see CONTRIBUTING.md)")
    elif not lic.strip().startswith("MIT") and not (skill_dir / "LICENSE").is_file():
        errors.append("license must be MIT (start the field with \"MIT\"); only a skill that ships its own LICENSE file may differ")

    meta = fm.get("metadata")
    if not isinstance(meta, dict):
        errors.append("'metadata' with 'author' and 'category' is required (see CONTRIBUTING.md)")
    else:
        bad = [k for k, v in meta.items() if not isinstance(v, str)]
        if bad:
            errors.append(f"metadata values must be strings (quote them): {bad}")
        if not meta.get("author"):
            errors.append("metadata.author is required")
        if category_title and meta.get("category") != category_title:
            errors.append(f"metadata.category must be \"{category_title}\" (the title of skills/{category}/README.md)")
    return errors


def main() -> int:
    problems: dict[str, list[str]] = {}

    def add(where: str, msg: str):
        problems.setdefault(where, []).append(msg)

    market = json.loads(MARKETPLACE.read_text(encoding="utf-8"))
    plugins = {p["name"]: p for p in market.get("plugins", [])}
    listed = {}
    for pname, plugin in plugins.items():
        for path in plugin.get("skills", []):
            listed[path.removeprefix("./").rstrip("/")] = pname
            if not (ROOT / path).is_dir():
                add("marketplace.json", f"plugin '{pname}' lists {path}, which does not exist")

    root_readme = ROOT_README.read_text(encoding="utf-8")
    seen_names: dict[str, str] = {}
    count = 0

    for cat_dir in sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir()):
        category = cat_dir.name
        cat_readme = cat_dir / "README.md"
        title = None
        if not cat_readme.is_file():
            add(f"skills/{category}", "missing README.md")
            cat_text = ""
        else:
            cat_text = cat_readme.read_text(encoding="utf-8")
            first = cat_text.lstrip().splitlines()[0] if cat_text.strip() else ""
            title = first[2:].strip() if first.startswith("# ") else None
            if not title:
                add(f"skills/{category}/README.md", "must start with a '# Category Title' heading")
        if category not in plugins:
            add("marketplace.json", f"no plugin named '{category}' for skills/{category}/")

        for skill_dir in sorted(p for p in cat_dir.iterdir() if p.is_dir()):
            count += 1
            rel = f"skills/{category}/{skill_dir.name}"
            for msg in check_skill(skill_dir, category, title):
                add(rel, msg)
            if skill_dir.name in seen_names:
                add(rel, f"skill name also used by {seen_names[skill_dir.name]}")
            seen_names[skill_dir.name] = rel
            if listed.get(rel) != category:
                add(rel, f"must be listed under plugin '{category}' in .claude-plugin/marketplace.json")
            if f"({rel}/)" not in root_readme:
                add(rel, "must be linked in the catalog in README.md")
            if f"(./{skill_dir.name}/)" not in cat_text:
                add(rel, f"must be linked in skills/{category}/README.md")

    for path, pname in listed.items():
        if not path.startswith("skills/") or path.count("/") != 2:
            add("marketplace.json", f"{path} should be skills/<category>/<skill>")

    if problems:
        for where, msgs in problems.items():
            print(f"\n{where}")
            for msg in msgs:
                print(f"  - {msg}")
        total = sum(len(m) for m in problems.values())
        print(f"\n{total} problem(s) found.")
        return 1
    print(f"All {count} skills are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
