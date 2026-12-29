# Research Notes: Handbook Provenance and Verification Flags

## Source

*Modern Game Craft and Agentic Production* — a research handbook supplied to
this project as working notes (about 13,300 words). It synthesizes agentic
engineering practice (engine CLIs, MCP bridges, portable skills, guard hooks,
single-writer + isolated evaluator), asset pipelines and licensing, game feel,
narrative systems, retention/monetization ethics, Steam economics and
discoverability, demo/festival discipline, a reference architecture, and a
50-point audit rubric.

This kit paraphrases and synthesizes that material; it does not reproduce the
handbook text. Craft guidance (feel constants, production sequencing,
narrative models, verification discipline) is consistent with widely known
shipped-game practice and is presented as starting points to tune.

## Verification status: read this before acting on numbers

The handbook's specific 2025-2026 statistics and product claims are
**unverified research notes, not established fact**. They include, among
others:

- Steam market size, annual release volume, median/mean revenue, review
  thresholds, and genre hit rates.
- Wishlist conversion medians/percentiles, sales-per-wishlist ratios,
  viability floors and launch tiers, demo/festival wishlist gains and
  multipliers, long-tail multipliers.
- AI-disclosure prevalence and review/sentiment penalties.
- Engine/tool versions, release dates, pricing, star counts, download
  counts, benchmark scores, and multi-agent performance percentages.
- Regulatory claims: loot-box age ratings, regional bans, draft legislation,
  enforcement settlements and fines, union agreements.
- Asset-tool licence terms (free-tier restrictions, attribution duties,
  region exclusions, commercial-use caps).

Any of these may be wrong, stale, confounded, or hallucinated. In this kit
they appear only as flagged starting assumptions (notably in
`skills/steam-launch-and-discoverability`, `skills/monetization-and-ethics`,
`skills/art-and-audio-pipeline`, and `tools/wishlist_math.py` defaults).

**Rule for agents:** re-verify volatile numbers — prices, conversion rates,
platform rules, regulations, tool versions, licence terms — against primary
sources (platform documentation, current analyst data, the licence text
itself) before committing money, dates, store copy, or legal posture. Record
the source and verification date in the project decision log. Never present
a research-note number to a human as established fact.

## What was adapted where

| Handbook theme | Kit location |
| --- | --- |
| Agentic stack, bridges, guard hooks, single-writer/evaluator | `AGENTS.md`, `skills/engine-bridges-mcp`, engine skills, `mcp/` |
| Asset pipelines, licensing, AI disclosure | `skills/art-and-audio-pipeline`, `templates/asset-ledger.md`, `skills/release-and-compliance` |
| Production method, slice discipline, playtesting | `skills/production-planning`, `playbooks/`, `skills/playtesting-and-qa` |
| Game feel constants, fairness, dynamic difficulty | `skills/game-feel-and-juice` |
| Narrative models, dialogue, environmental storytelling | `skills/narrative-systems` |
| Psychology, loops, dark patterns, regulation | `skills/monetization-and-ethics`, `skills/game-design-mechanics` |
| Steam economics, capsule/trailer, demo/festival | `skills/steam-launch-and-discoverability`, `tools/wishlist_math.py`, `playbooks/demo-and-next-fest.md` |
| 50-point audit rubric | `checklists/game-feel-retention-audit.md`, `tools/audit_score.py` |
| Reference architecture, hooks, skill specs | `AGENTS.md`, `tools/scaffold_game.py`, `mcp/` |
| Reading/tool index | `research/references.md` (titles/authors as given, unverified) |
