#!/usr/bin/env python3
"""Validate the game-studio-agent kit.

Checks:
- required files exist
- every skills/*/SKILL.md has YAML frontmatter with name + description,
  and the name matches its directory
- internal Markdown links resolve to files inside the repo
- no absolute local home paths leak into Markdown files

Usage: python3 tools/validate_repo.py [repo_root]
Exit code 0 = valid, 1 = problems found.
"""
import os
import re
import sys

REQUIRED = [
    "README.md", "AGENTS.md", "CONTRIBUTING.md", "CHANGELOG.md",
    "NOTICE.md", "LICENSE", ".gitignore",
    "checklists/game-feel-retention-audit.md",
    "tools/validate_repo.py", "tools/scaffold_game.py",
    "tools/audit_score.py", "tools/wishlist_math.py",
]
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
HOME_RE = re.compile(r"/home/[^/\s)]+|/Users/[^/\s)]+|[A-Za-z]:\\Users\\")


def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    fields = {}
    for line in text[4:end].splitlines():
        if ":" in line:
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip()
    return fields


def validate(root):
    errors = []
    root = os.path.abspath(root)
    for rel in REQUIRED:
        if not os.path.isfile(os.path.join(root, rel)):
            errors.append(f"missing required file: {rel}")

    skills_dir = os.path.join(root, "skills")
    skill_count = 0
    if os.path.isdir(skills_dir):
        for name in sorted(os.listdir(skills_dir)):
            path = os.path.join(skills_dir, name, "SKILL.md")
            if not os.path.isfile(path):
                errors.append(f"skills/{name}/ has no SKILL.md")
                continue
            skill_count += 1
            with open(path, encoding="utf-8") as fh:
                fm = parse_frontmatter(fh.read())
            if not fm:
                errors.append(f"skills/{name}/SKILL.md: missing frontmatter")
                continue
            if fm.get("name") != name:
                errors.append(
                    f"skills/{name}/SKILL.md: frontmatter name "
                    f"{fm.get('name')!r} != directory {name!r}")
            if not fm.get("description"):
                errors.append(f"skills/{name}/SKILL.md: empty description")

    md_count = 0
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in (".git", "__pycache__")]
        for fn in filenames:
            if not fn.endswith(".md"):
                continue
            md_count += 1
            path = os.path.join(dirpath, fn)
            rel = os.path.relpath(path, root)
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
            if HOME_RE.search(text):
                errors.append(f"{rel}: contains an absolute local home path")
            for target in LINK_RE.findall(text):
                target = target.strip().strip("<>")
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target_path = target.split("#")[0].split(" ")[0]
                if not target_path:
                    continue
                resolved = os.path.normpath(
                    os.path.join(os.path.dirname(path), target_path))
                if not os.path.exists(resolved):
                    errors.append(f"{rel}: broken internal link -> {target}")
    return errors, {"skills": skill_count, "markdown_files": md_count}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    root = argv[0] if argv else os.path.dirname(
        os.path.dirname(os.path.abspath(__file__)))
    errors, stats = validate(root)
    print(f"checked {stats['markdown_files']} markdown files, "
          f"{stats['skills']} skills under {root}")
    if errors:
        print(f"INVALID: {len(errors)} problem(s)")
        for err in errors:
            print(f"  - {err}")
        return 1
    print("VALID: required files present, frontmatter ok, links resolve")
    return 0


if __name__ == "__main__":
    sys.exit(main())
