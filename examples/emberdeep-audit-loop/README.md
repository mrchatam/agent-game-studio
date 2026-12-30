# Worked example: the Emberdeep audit loop

Three runs of this kit's
[50-point audit](../../checklists/game-feel-retention-audit.md) against a
real game, with a fix round after each audit. This is the loop the kit
prescribes — isolated evaluator, evidence-ranked fixes, verification on the
exact shipped build, human approval before publishing — run end to end on
[Emberdeep](https://github.com/mrchatam/emberdeep), a free browser dungeon
crawler ([play it](https://mrchatam.github.io/emberdeep/)) built in about a
day by AI coding agents under human direction. All three audits and all
three fix rounds happened on 2026-12-30.

Score files: [`audit-1.json`](audit-1.json), [`audit-2.json`](audit-2.json),
[`audit-3.json`](audit-3.json) — run them through the scorer:

```bash
python3 tools/audit_score.py examples/emberdeep-audit-loop/audit-1.json
```

## Method

Each audit followed the kit's evaluator rules (AGENTS.md §2):

- **Isolated evaluator**: a fresh agent context that did not build the game
  and was not shown previous scores (no anchoring).
- **Normal path**: title screen, default hero, no cheats, no teleports,
  ~7–8 minutes of play.
- **Score only what was observed**: an item the evaluator never reached
  scores 0 and is marked "not observed" — which is different from an
  observed failure, and the distinction matters below.
- **Intent before flaw**: known design decisions (pet bought from the
  merchant, checkpoint-only saving, Boss Rush warmup waves) were not scored
  as bugs.
- Fixes were verified headlessly on the exact single-file bundle that
  ships, screenshots were shown to the human owner, and nothing was
  published without their approval of that round.

One protocol slip to learn from: audit 3's evaluator prompt paraphrased the
rubric items (e.g. item 9 became "fail state teaches" instead of "player-
favoring fairness"). Category totals stay comparable; item-level diffs
between audit 2 and 3 do not. Pin the rubric text in the evaluator prompt.

## The arc: 32 → 30 → 34

| Area (of 10) | Audit 1 | Audit 2 | Audit 3 |
| --- | --- | --- | --- |
| First 60 Seconds | 7 | 8 | 7 |
| Core Feel and Forgiveness | 6 | 5 | 4 |
| Loop Depth and Pacing | 8 | 7 | 8 |
| Narrative Cohesion | 6 | 3 | 6 |
| Ethics, Accessibility, Storefront | 5 | 7 | 9 |
| **Total (of 50)** | **32** | **30** | **34** |
| Progress reached | Floor 1, boss never reached | Floor 2, boss killed | Floor 2, boss killed, event resolved |
| Zero-scored items | 3 (barks, accessibility, disclosure) | 2 (dialogue, barks) | 2 (both "not observed" — evaluator never died) |

Honest framing: **34 is still below the kit's 35 internal-milestone gate**,
and the rubric is calibrated for a public commercial demo while Emberdeep
is a free one-day build. Read the score as a remediation list, not a
verdict. The signal is in the diffs and the zeros, not any single total:
observed-failure zeros went 3 → 2 → 0, and play deepened every round.

### Why the score dipped after verified fixes

Audit 2 scored *lower* than audit 1 even though every round-1 fix verified
in play (accessibility 0→1, disclosure 0→2, teach-by-doing 1→2). Three
causes, in order of importance:

1. **Deeper play exposes more.** Audit 1 never reached the boss; audit 2
   killed it and found the kill anticlimactic, the same guardian template
   repeated on Floor 2, and a weak potion economy. A better game gave the
   evaluator more surface to fault.
2. **Single-evaluator variance.** Subjective rows moved ±1 with no code
   change (dialogue 1→0, consent 2→1, ludonarrative 2→1…). Treat a lone
   audit total as ±3. Chase zero-elimination and repeated findings, not
   the number.
3. **"Not observed" zeros.** Audit 3's only zeros were fail-state/retry
   items the evaluator never triggered because they never died. Protocol
   depresses the score; that is preferable to guessing, but say so when
   reporting.

## Round by round

### Audit 1 — 32/50 → fix round 1 (live `ef4f6b5`)

Top findings: objective marker pointed through walls (boss never reached in
~8 min — highest impact); empty potion slots with no feedback; no
accessibility options (pause was Resume/Return only); no in-game AI
disclosure (README disclosed, the game didn't); no reactive barks.

Fixes: BFS path-aware marker (distance = path tiles, arrow at a path
waypoint — across 300 generated floors, 299 needed a >15% detour vs the
straight line the old marker implied); 2 starting tonics with empty-slot
and full-HP feedback; pause-menu shake/hit-flash toggles, music/SFX
volume, controls list, persisted; title disclosure footer.

Verification: 18/18 headless checks on the exact shipped bundle, zero
console errors; pathfinding unit test (maze routes through the only gap,
104t vs 44t straight; sealed target returns null); screenshots approved by
the owner before publishing; live build re-checked after deploy.

### Audit 2 — 30/50 → fix round 2 (live `640f86e`)

Top findings: boss kill anticlimactic (no nameplate, HP bar, or banner —
the kill was inferred from the objective flipping); marker *perceived* as
crow-flies despite being path-aware; potion economy weak (+20 heal against
a ~97 HP skeleton fight, both tonics gone on Floor 1); still no barks or
dialogue; Quick Descend hidden past the START button.

Fixes: boss framing for key-bearers (root cause: the boss bar only
rendered for `m.boss` monsters, and the Gilded Guardian is a key-bearer,
not flagged boss); doorway-node marker arrow + minimap boss/doorway
markers + no close-range blanking + distance hysteresis; 3 starting tonics
healing max(35, 30% max HP); text barks (8 pools, no-repeat rotation, 8s
cooldown); Quick Descend on the title screen.

Verification: 14/14 headless checks, zero errors; doorway-waypoint unit
test; screenshots approved before publishing; live check reached the boss
bar organically by following the marker.

### Audit 3 — 34/50 → fix round 3 (live `9d8304e`)

Round-2 fixes observed organically: boss nameplate/bar/kill banner seen in
a real fight, marker mostly routed through doorways (41t→3t), tonic healed
+56 at 186 max HP, a level-up bark fired. Ethics/Access reached 9/10.

Top findings: five creation screens delay gameplay on the normal path;
enemies damaged the hero during/after a dialogue event; overlapping
floating text on level-up; marker still occasionally pointed into a wall;
wall/ledge collision visually ambiguous.

Fixes: creation fast-forward ("Begin descent as <Keeper>" on the first
screen, last-used choices remembered — measured 2 clicks title→gameplay,
full customization still 6); 1.0s invulnerability grace on every
modal-close (investigation showed the sim already halted during modals —
the free hit landed the frame the modal closed); hero floating text in
fixed lanes with priority eviction.

Verification: 31/31 headless checks, zero errors, including a staged
hostile-adjacent dialogue (HP unchanged open and through grace) and
simultaneous skill+level+heal+bark floaters all legible; screenshots
approved before publishing; live check confirmed remembered choices across
reload.

## Lessons for agents using this kit

- **Perception is the product.** The marker was functionally path-aware
  after round 1 and still read as Euclidean: 3-tile lookahead, 8-way
  arrow quantization, blanking at close range, a moving target making
  distance legitimately rise. "Correct in code" is not "readable in play."
  Audit what the player perceives; fix the presentation, not just the
  algorithm.
- **Root-cause over symptom.** "Boss has no HP bar" was not a missing
  feature; it was a flag mismatch (key-bearer ≠ boss). "Hit during
  dialogue" was not a missing pause; it was a missing grace window after
  close. Both fixes were small once the mechanism was named — and would
  have been wrong if built from the symptom.
- **Audit depth confounds the trend.** A falling score after fixes can
  mean the evaluator got further, not that the game got worse. Always
  report progress reached and zero-types (observed failure vs not
  observed) alongside the total.
- **Cheapest zeros first.** Disclosure (minutes) and accessibility toggles
  moved Ethics/Access 5→9 across two rounds. The audit's ranked
  cheapest-fix list, not the category order, should drive the fix round.
- **Verify the exact deliverable, then get approval on screenshots.**
  Every round was tested on the single-file bundle that actually ships
  (not the source tree), and the owner approved screenshots of that build
  before each publish. Staged tests were labelled staged; untested items
  (audio by ear, organic full boss fight in round 2) were reported as
  untested, not implied.
- **Preserve stated design intent.** Intentional choices (merchant pet,
  checkpoint saving) were communicated better, never "fixed" away.
  Evaluators score flaws; the owner owns intent.

## Still open (honest list)

- Marker still occasionally points into a wall/ledge (audit 3).
- Wall/ledge collision readability — hero can appear to stand on wall tops.
- No key remapping (accessibility stays 1/2); audio never assessed by ear
  in any audit; dialogue choices exist only via events, no branching story
  dialogue; identical guardian template repeats across early floors.
- Score 34/50 remains below the 35 gate. Next audit should also force a
  death so fail-state/retry items are observed, not zeroed by protocol.
