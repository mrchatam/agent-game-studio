# Changelog

All notable changes to this kit are documented here. Format loosely follows
Keep a Changelog; versions are kit versions, not game versions.

## [Unreleased]

### Added
- `vocabulary-audit` skill: evidence-graded HAVE/PARTIAL/MISSING/N/A
  breadth scan against a ~300-term industry vocabulary (selection after
  Ziwen/@ziwenxu_, MIT z-stack skill; attributed), cross-referenced with
  the 50-point audit as depth score. Skill count 17 → 18.
- Game-feel starting-constants table and missing techniques in
  `game-feel-and-juice` (layered impact sound, ghost health bar,
  animation cancels, attack slots, fair offscreen attacks, magnetism,
  camera look-ahead, teach/test/twist), juice-dosage evidence, and a
  toggle-off ship checklist; numbers paraphrased with attribution from
  Sulat AI & Tech News (2026-12-30).
- `retention-tactics` skill: 20 retention tactics (paraphrased with
  attribution) each with its honest implementation, ethical line, and
  trust limit; cross-referenced from `monetization-and-ethics` and
  `game-design-mechanics`. Skill count 16 → 17.

## [0.1.0] - 2026-12-30

### Added
- Studio operating system (`AGENTS.md`): roles, single-writer + isolated
  evaluator, budgets, gates, definition of done, verification, approval
  rules, ethics, security.
- 16 portable `SKILL.md` playbooks: game-design-mechanics (20-mechanic
  catalog, paraphrased with attribution), production-planning,
  engine-bridges-mcp, unity/unreal/godot/web development,
  art-and-audio-pipeline, narrative-systems, game-feel-and-juice,
  playtesting-and-qa, performance-optimization,
  steam-launch-and-discoverability, monetization-and-ethics,
  accessibility-and-localization, release-and-compliance.
- 6 lifecycle playbooks, 12 templates, 5 checklists including the 50-point
  game-feel/retention audit.
- Tools (Python 3 stdlib only): `validate_repo.py`, `scaffold_game.py`,
  `audit_score.py`, `wishlist_math.py`, with unittest tests.
- Worked example mapping the 20 mechanics onto a browser dungeon crawler,
  plus a sample audit input.
- Research notes with provenance and verification flags; references list;
  mechanics source attribution.
- MCP bridge config templates for Unity, Unreal, Godot, Blender, Playwright.
- MIT licence scoped to original kit content; NOTICE with third-party
  carve-outs.
