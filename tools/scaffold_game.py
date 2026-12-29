#!/usr/bin/env python3
"""Scaffold a new game project from this kit's templates.

Creates docs/ (from templates/ when available), specs/, tests/, assets/
with a provenance ledger header, an AGENTS.md stub pinning engine and
budgets, a README, and a .gitignore. Refuses to overwrite a non-empty
directory unless --force is given.

Usage:
  python3 tools/scaffold_game.py "My Game" --engine godot --out ../my-game
"""
import argparse
import os
import shutil
import sys

ENGINES = ("unity", "unreal", "godot", "web", "other")

AGENTS_STUB = """# AGENTS.md — {name}

Studio process, verification, ethics, and approval rules come from the
game-studio-agent kit (its AGENTS.md). This file pins project specifics.

## Project pins
- Engine: {engine} (pin exact version here before first feature)
- Renderer / physics / input:
- Target hardware (weakest supported):
- Build command:
- Test command:

## Budgets (set before adding systems)
- Performance: p95 frame time __ ms; active entities __; draw calls __; memory __
- Density: enemies/traps/props/loot per area __; simultaneous prominent sounds __
- Pacing: new mechanics at once = 1; time to core play <= 60 s; first payoff <= 90 s

## Rules
- Single writer for gameplay/scene state; isolated evaluator verifies.
- Never hand-edit engine binaries or serialized scene graphs.
- Verify APIs against the pinned engine version; no member = do not emit.
- Play the exact deliverable build; screenshots + measured numbers before presenting.
- Human approves posting/publishing/spending/submitting, of the exact artifact.
- Every asset logged in assets/provenance.csv at creation; unknown licence = does not ship.
"""

README_STUB = """# {name}

- Engine: {engine} (pin exact version in AGENTS.md)
- Status: concept / prototype

## Docs
- `docs/` — design document, pitch, decision log, risk register, launch plan
- `specs/` — numerical specs and budgets
- `assets/provenance.csv` — asset licence/disclosure ledger
- `tests/` — unit and headless playtest suites
"""

PROVENANCE_HEADER = ("asset_path,type,source_or_tool,plan_tier_at_creation,date,"
                     "licence,attribution_required,region_exclusions,"
                     "ai_generated,store_disclosure_flag,human_qa_passed\n")

GITIGNORE = """# Engine caches and generated files
Library/
Temp/
Intermediate/
Saved/
.godot/
__pycache__/
*.pyc
# Secrets
.env
*.keystore
# OS/editor
.DS_Store
.idea/
.vscode/
# Large binaries belong in Git LFS, not plain Git
*.uasset filter=lfs diff=lfs merge=lfs -text
*.umap filter=lfs diff=lfs merge=lfs -text
"""


def scaffold(name, engine, out, force=False, kit_root=None):
    if engine not in ENGINES:
        raise ValueError(f"engine must be one of {ENGINES}")
    out = os.path.abspath(out)
    if os.path.isdir(out) and os.listdir(out) and not force:
        raise FileExistsError(
            f"{out} exists and is not empty; pass --force to scaffold into it")
    created = []
    for sub in ("docs", "specs", "tests", "assets", "src"):
        os.makedirs(os.path.join(out, sub), exist_ok=True)

    def write(rel, text):
        path = os.path.join(out, rel)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        created.append(rel)

    write("AGENTS.md", AGENTS_STUB.format(name=name, engine=engine))
    write("README.md", README_STUB.format(name=name, engine=engine))
    write(".gitignore", GITIGNORE)
    write(os.path.join("assets", "provenance.csv"), PROVENANCE_HEADER)
    write(os.path.join("specs", "game-spec.md"),
          f"# Game Spec — {name}\n\nNumerical targets live here: speeds, jump "
          "heights, tile metrics, budgets. The coder never guesses mechanics "
          "this spec should pin.\n")
    write(os.path.join("tests", "README.md"),
          "# Tests\n\nTier 1 unit tests, tier 2 headless deterministic "
          "playtests (fixed seed/timestep), tier 3 target-hardware perf. "
          "Scan engine output for errors even on exit code 0.\n")

    if kit_root is None:
        kit_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    templates = os.path.join(kit_root, "templates")
    if os.path.isdir(templates):
        for fn in sorted(os.listdir(templates)):
            if fn.endswith(".md"):
                shutil.copyfile(os.path.join(templates, fn),
                                os.path.join(out, "docs", fn))
                created.append(os.path.join("docs", fn))
    return created


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("name", help="game title")
    p.add_argument("--engine", default="other", choices=ENGINES)
    p.add_argument("--out", required=True, help="target directory")
    p.add_argument("--force", action="store_true",
                   help="scaffold into a non-empty directory")
    args = p.parse_args(argv)
    try:
        created = scaffold(args.name, args.engine, args.out, args.force)
    except (FileExistsError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"Scaffolded {args.name!r} ({args.engine}) into {args.out}:")
    for rel in created:
        print(f"  {rel}")
    print("Next: pin engine version + budgets in AGENTS.md, fill "
          "docs/one-page-pitch.md, build the mechanic-first prototype.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
