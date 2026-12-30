---
name: game-design-mechanics
description: Select, combine, and audit core game mechanics from a catalog of 20 proven patterns. Use when designing a core loop, choosing mechanics for a concept, fixing a flat prototype, or auditing why a game is not fun.
---

# Game Design Mechanics

## When to use

- Designing a new game's core loop or session structure
- A prototype works but feels flat, and you need candidate mechanics
- Auditing an existing game for missing tension, reward, or replay pull
- Deciding which mechanics to cut when scope exceeds budget

## Inputs

- One-paragraph game concept and target player
- Genre, session length, platform/input
- Current mechanic list (if auditing)
- Performance/density/pacing budgets from AGENTS.md §4

## Procedure

1. Name the fantasy and the core verb first. Mechanics serve the verb; if a mechanic does not sharpen the verb, the session goal, or the meta goal, it is decoration.
2. Pick 3–5 primary mechanics from the catalog below that form a loop: one that creates tension, one that pays off, one that varies runs, one that pulls the player back. More than five primaries usually means no primary.
3. Check pairwise interactions: each primary should feed or threaten at least one other (synergy, counters, shared resource). Isolated mechanics are cut candidates.
4. Prototype the riskiest interaction on bare geometry before art. If it is not fun with boxes, art will not save it.
5. Teach each mechanic in play, one at a time, in a calm moment, gated on the player doing it; combine only after each is understood alone.
6. Audit with the failure column: for each mechanic in the game, check its named common mistake explicitly in a playtest.
7. Score the result with checklists/game-feel-retention-audit.md items 11–14 (loop depth and pacing).

## Outputs

- Mechanic selection table: mechanic, role in loop, interaction partners, teaching moment, budget cost
- Cut list with reasons
- Playtest questions targeting each mechanic's common mistake

## Quality bar

- A stranger can state the core loop after 5 minutes of play
- At least two mechanics visibly interact in the first session
- Every mechanic has a teaching moment and a budget line

## Common failures

- Mechanic soup: many systems, no loop. Fix by cutting to 3–5 primaries.
- Copying a reference game's mechanic without its supporting economy/pacing.
- Rewarding everything: when every action pays, no action matters.
- Hiding the rules: players cannot optimize what they cannot see.

## The 20-mechanic catalog (paraphrased)

Source: 20 mechanics cards by Gogna (@gognaa), paraphrased in our own words;
see `research/mechanics-source.md` for attribution. Tuning numbers are
starting points to tune in hand.

| # | Mechanic | Core idea | Build notes | Common mistake |
| --- | --- | --- | --- | --- |
| 1 | Risk and Reward | The dangerous route pays more than the safe one | Show both options and both payoffs before the player commits; put the prize next to the danger | Overpaying risk until the safe route is never correct |
| 2 | Press Your Luck | Bank winnings now or push for more and risk busting | Clear cash-out point, growing prize, one visible bust risk | Banking automatically, deleting the decision |
| 3 | The Combo Meter | Chained hits raise a multiplier while a short timer (~2 s) drains; each hit refills it | Refill + raise multiplier per hit; make the streak louder/brighter/higher-pitched as it grows | Letting one repeated move sustain the combo forever |
| 4 | Perfect Timing | An input in a narrow sweet spot earns a bonus | Readable cue; perfect window ~80–120 ms for ~3× effect as a starting point; distinct perfect/good feedback | Hiding the cue so success feels random |
| 5 | Pick One of Three | Draft one upgrade from three offered | Options change playstyle, not just numbers; pause the action to choose | One option obviously best, or all three alike |
| 6 | Synergy | Pieces multiply each other's value | Shared tags/themes; items that feed each other; allow powerful 'broken' combinations | Balancing until nothing is ever overpowered |
| 7 | Hard Counters | An enemy/obstacle negates the favorite tactic, forcing adaptation | Three-type loop (e.g. Fast/Heavy/Ranged); telegraph the counter; always provide an answer tool | Counters so strong the fight is decided before it starts |
| 8 | One Resource, Two Uses | One pool spent both to survive and to attack | Both uses tempting; refills earned through risky play | Free refill over time, so players hide and wait |
| 9 | Telegraphed Danger | Show exactly where an attack will land before it hits | Wind-up ~0.6 s → fast strike → recovery opening; danger shape matches the hit shape | Reusing one wind-up animation for different attacks |
| 10 | The Power Spike | A temporary burst of dominance after being hunted/weak | ~10 s of being unstoppable; gate behind effort or danger | Handing it out so often it stops feeling special |
| 11 | The Comeback | A trailing player gets subtle help that keeps the contest alive | Preserve some leader advantage; make recovery dramatic, not automatic | Rubber-banding so obvious it feels rigged |
| 12 | The Closing Space | The arena shrinks, forcing encounters | Visible timer/warning; pressure toward center; reward staying in danger | Closing so fast players die to the zone, not each other |
| 13 | So Close | A near miss motivates one more attempt | Show distance to goal / progress % on loss; instant retry | Faking the near miss — players detect it and trust dies |
| 14 | Instant Retry | Restart after failure in under a second | One-button restart, no menus/loading, preserve momentum | Long death animations or menus between attempts |
| 15 | The Surprise Reward | Mostly small rewards, rare jackpot | ~1-in-20 jackpot with a pity guarantee (e.g. by 30) as a starting point; celebrate visibly | Selling the surprise for real money (see monetization-and-ethics) |
| 16 | Race Your Ghost | Replay your best run as a translucent rival | Record runs; show split-time deltas | Offering only the world-record ghost, which discourages |
| 17 | The Hidden Shortcut | A secret route rewards exploration | Hint early, show the locked route before it opens; save ~10–15% of level time | Hiding it so well nobody finds it |
| 18 | Tension and Release | Alternate pressure peaks with calm recovery | Escalating waves, safe breather spaces, reward after the peak | Constant intensity, which exhausts players |
| 19 | Tools That Open the World | A new ability unlocks old areas | Show locked places early; tool useful beyond opening doors; encourage revisiting | A tool that opens exactly one door |
| 20 | Systems That Collide | Global rules interact into emergent solutions | Write rules, not scripts (fire burns grass everywhere); connect each system to ≥2 others; leave fair exploits in | Blocking every clever solution except the designer's intended one |

## Selecting and combining

- **Tension pair:** Risk and Reward + Press Your Luck, or Closing Space +
  Telegraphed Danger. Tension needs a visible price and a visible clock.
- **Buildcraft pair:** Pick One of Three + Synergy, policed by Hard Counters.
- **Session pair:** So Close + Instant Retry. Near-miss pull only works when
  retrying is free.
- **Exploration pair:** Tools That Open the World + Hidden Shortcut, paced by
  Tension and Release.
- **Mastery pair:** Perfect Timing + Combo Meter, taught separately, combined
  late.
- Every added mechanic must name its teaching moment and budget cost, or it
  waits (AGENTS.md §4).
- This catalog is about why a session is fun. Why a player returns tomorrow
  is the retention layer — see `skills/retention-tactics/SKILL.md`, which
  cross-references the eight mechanics that appear in both catalogs and
  states the ethical line for each retention tactic.

Governed by `AGENTS.md` in this kit: budgets before systems, single writer + isolated evaluator, verify the exact deliverable, human approval for outward actions.
