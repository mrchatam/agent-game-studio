# Game Studio Agent

Everything an AI agent needs to operate as a professional game studio: an
operating system for roles, budgets, gates, and verification; portable
`SKILL.md` playbooks for design, engineering, art, audio, QA, and launch;
lifecycle playbooks; fill-in templates; audit checklists; and small,
dependency-free Python tools for scaffolding a game project, scoring a
game-feel audit, estimating launch wishlist math, and validating this kit.

The core is engine-agnostic. Engine-specific modules cover Unity, Unreal
Engine, Godot, HTML5/web, and Blender. The kit is harness-portable: it is
plain Markdown plus Python 3 standard-library scripts, usable from Claude
Code, Cursor, Codex, Muse, or any agent that can read files and run shell
commands.

## Who this is for

- A solo developer directing one agent (or a small team of agents) that must
  cover design, code, art, audio, QA, and release without losing coherence.
- A small studio that wants its production discipline written down in a form
  agents actually follow: budgets, gates, definition of done, approval rules.
- Anyone who has watched an agent produce a feature-complete game that runs
  badly, teaches nothing, and overwhelms the player — and wants the guardrails
  that prevent that.

## Quickstart for an agent

Read in this order, then start work:

1. [`AGENTS.md`](AGENTS.md) — the studio operating system. Roles, the
   single-writer + isolated-evaluator rule, budgets, gates, verification,
   approval rules, ethics, security. This file outranks everything else here.
2. [`playbooks/new-game-kickoff.md`](playbooks/new-game-kickoff.md) — if
   starting a game. It sequences concept, budgets, prototype, and the first
   approval packet.
3. The one or two skills in [`skills/`](skills/) that match the current task
   (each skill says when to use it). Do not load all eighteen; load on demand.
4. [`checklists/game-feel-retention-audit.md`](checklists/game-feel-retention-audit.md)
   before calling anything a vertical slice, demo, or launch candidate.
5. [`research/handbook-notes.md`](research/handbook-notes.md) — provenance of
   the research behind this kit and which claims must be re-verified before
   you act on them.

To start a new game project from the templates:

```bash
python3 tools/scaffold_game.py "My Game" --engine godot --out ../my-game
```

To validate this kit after editing it:

```bash
python3 tools/validate_repo.py
python3 -m unittest discover -s tools/tests -v
```

## Repository map

| Path | What it contains |
| --- | --- |
| [`AGENTS.md`](AGENTS.md) | Studio operating system: roles, authority, budgets, gates, done, verification, ethics, security |
| [`skills/`](skills/) | 18 portable `SKILL.md` playbooks (design, retention, production, engines, art/audio, narrative, feel, vocabulary audit, QA, performance, Steam, monetization, accessibility, compliance) |
| [`playbooks/`](playbooks/) | Lifecycle playbooks: kickoff → vertical slice → demo/Next Fest → launch week → live ops → postmortem |
| [`templates/`](templates/) | Fill-in documents: GDD, pitch, slice plan, decision log, asset ledger, playtest/bug reports, risk register, launch plan, wishlist worksheet, postmortem, screenshot-approval packet |
| [`checklists/`](checklists/) | 50-point game-feel/retention audit, pre-launch, store-page, accessibility, release-compliance checklists |
| [`tools/`](tools/) | Stdlib-only Python: `validate_repo.py`, `scaffold_game.py`, `audit_score.py`, `wishlist_math.py`, plus tests |
| [`examples/`](examples/) | Worked examples: 20 mechanics mapped onto a browser dungeon crawler, and that game's three-audit fix loop (32 → 30 → 34) |
| [`research/`](research/) | Source notes, provenance, verification flags, references |
| [`mcp/`](mcp/) | Example MCP bridge configs per engine (templates only, with safety warnings) |

## Using it with different harnesses

- **Claude Code / Codex / Cursor / Muse:** point the agent at this repo,
  tell it to read `AGENTS.md` first, and copy or symlink the skills you need
  into the game project's skill directory. Keep the root instructions lean;
  skills load on demand.
- **Any other harness:** the skills are plain Markdown with YAML frontmatter
  (`name`, `description`). Paste or attach the relevant `SKILL.md` when a task
  matches its trigger.
- **In a game project:** run `tools/scaffold_game.py` to generate the project
  skeleton (docs, decision log, asset ledger, `AGENTS.md` stub) and then pin
  your engine version, build commands, and budgets in that stub.

## Operating principles (the short version)

1. **Budgets before systems.** Performance, density, and pacing budgets are set
   before features are added. A feature is unfinished until its frame cost,
   screen space, and teaching moment are accounted for.
2. **Single writer, isolated evaluator.** One agent writes gameplay/scene
   state at a time; a separate context verifies. Parallelize reading and
   research, never tightly coupled writes.
3. **Verify the exact deliverable.** Play the build the player receives, not
   the source modules. Screenshots, measured numbers, console-error checks.
4. **Teach in play.** One mechanic at a time, gated on the player doing it,
   introduced calmly before it is combined with others.
5. **Humans approve outward actions.** Posting, publishing, spending, and
   submitting always need explicit human approval of the exact artifact.
6. **Ethical retention only.** No predatory monetization, no dark patterns,
   honest AI disclosure, a licensing ledger for every asset.

## Provenance and verification disclaimer

This kit synthesizes three sources (details in
[`research/handbook-notes.md`](research/handbook-notes.md) and
[`research/mechanics-source.md`](research/mechanics-source.md)):

1. A research handbook, *Modern Game Craft and Agentic Production*, supplied
   as working notes. Its craft guidance (feel constants, production method,
   narrative systems) is broadly consistent with well-known shipped-game
   practice, but its specific 2025–2026 statistics — market sizes, conversion
   rates, star counts, tool versions, regulatory dates — are **unverified
   research notes, not established fact**. Numbers in this kit that come from
   it are flagged as starting points. **Re-verify volatile numbers (prices,
   conversion rates, platform rules, regulations, tool versions) against
   primary sources before acting on them.**
2. A set of 20 game-mechanics cards published by Gogna (@gognaa) on X,
   paraphrased here with attribution. No card text or images are reproduced.
3. Hard-won lessons from building a browser dungeon crawler with agents
   (performance/density/pacing budgets, tutorial pacing, intentional-design
   vs. bug, screenshot approval before posting).

Tuning constants (coyote time, hitstop, shake, reward rates) are starting
points to tune in hand, never laws. Market math is an estimator with explicit
assumptions, not a forecast.

## Licence and attribution

Original kit content (skills, playbooks, templates, checklists, tools,
examples) is MIT-licensed — see [`LICENSE`](LICENSE). Third-party material
is carved out in [`NOTICE.md`](NOTICE.md): Gogna's mechanics cards are
paraphrased and attributed (no card text or images included, not covered by
MIT), the research handbook is summarized with its claims flagged
unverified, and named games/tools/trademarks belong to their owners.

## Status

Version 0.1.0 — initial public kit (`mrchatam/agent-game-studio`).

Contributions: see [`CONTRIBUTING.md`](CONTRIBUTING.md). Changes:
[`CHANGELOG.md`](CHANGELOG.md).
