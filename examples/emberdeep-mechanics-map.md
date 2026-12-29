# Example: Mapping 20 Mechanics onto a Browser Dungeon Crawler

Labelled example. Emberdeep is a public, agent-built browser dungeon crawler
(24 floors, multiple heroes/biomes/bosses, companion + pet, shop, stat checks)
built in about a day. This map applies
`skills/game-design-mechanics` to it: what is already in, what is missing,
and the top additions — each with budget and teaching cost, per AGENTS.md §4.
Mechanic descriptions are paraphrased; source attribution is in
`research/mechanics-source.md`.

## Already in (keep, polish)

| Mechanic | Where it shows up | Polish note |
| --- | --- | --- |
| Pick One of Three | Level-up power/stat choices | Ensure options change playstyle, not only numbers; pause action while choosing |
| Synergy | Weapons, skills, companion/pet, stat builds | Surface tags so synergies are discoverable, not accidental |
| Hard Counters | Monster variety (ranged, regenerating, aggro types), stat-gated obstacles | Telegraph counters; always leave an alternative solution, no soft locks |
| Telegraphed Danger | Boss/enemy attack shapes | Danger shape must match hit shape; wind-up reactable (>200 ms) |
| Tension and Release | Floor rhythm, checkpoint saves, shop/breather spaces | Name warmup waves and checkpoint rules in-game; intentional design needs communication |
| Tools That Open the World | Stat checks (strength/stealth/magic) opening routes | Show locked routes early; multiple solutions per obstacle |
| The Hidden Shortcut | Hidden places/treasures/traps | Clue-based discovery, never labels; shortcut saves real time |
| Surprise Reward | Chests/barrels, rare drops | Keep jackpot rare with pity guarantee; rewards inside containers, not scattered |
| Risk and Reward | Deeper floors, optional dangers for better loot | Show both routes and payoffs before commitment |
| Instant Retry (partial) | Checkpoint respawn | Measure death-to-control time; target under a second of friction |

## Missing or weak (candidates)

| Mechanic | Gap | Cost |
| --- | --- | --- |
| The Combo Meter | Hits do not chain into a visible streak/multiplier | Low: timer + multiplier + escalating feedback; teach after first fight |
| Press Your Luck | No bank-or-push decision between floors | Medium: extraction/banking choice with visible bust risk |
| One Resource, Two Uses | Health/mana pools are separate; no shared-pool tension | Medium: economy rebalance; refill only via risky play |
| So Close | Death screen does not show progress-to-goal | Low: floor/boss progress % on death + instant retry |
| Race Your Ghost | No best-run rival for repeat floors | Medium: run recording; offer own-best ghost, not world record |
| Systems That Collide | Elements/traps mostly scripted, few global rules | High: rule-based interactions (fire/oil/water) need perf budget |
| The Power Spike | Level-ups are gradual; no temporary dominance moment | Low-medium: timed unstoppable window after milestone |
| Perfect Timing | Dodge exists but no sweet-spot bonus | Low: 80-120 ms window starting point, distinct feedback |
| The Comeback / Closing Space | Single-player crawler; weak fit | Skip: genre mismatch is a valid cut reason |

## Top 3 additions (impact per budget)

1. **So Close + Instant Retry polish.** Death shows floor/boss progress and
   best run; one-button retry. Cheapest retention win; no new systems.
2. **The Combo Meter.** A 2-second refill timer with rising multiplier and
   pitch-escalating hit sounds turns existing combat into a streak game.
   Teach in the second fight, combine with counters later. Watch density:
   feedback must not obscure telegraphs.
3. **Press Your Luck between floors.** Bank loot and heal, or push deeper
   for multiplied rewards with a visible bust risk (e.g. cursed floor
   modifier). Creates the session-level decision the crawler currently
   lacks. Prototype on one floor pair before rolling out.

## Lessons this example encodes

- Budgets before systems: density/perf/pacing caps were the difference
  between a cramped, slow build and a playable one.
- Teach in play, one step at a time, gated on doing.
- Intentional design (pet bought from merchant, boss warmup waves,
  checkpoint-only saving) is not a bug list; fix the wording that fails to
  tell the player.
- Verify the exact deliverable file; screenshot approval before posting a
  replacement version; keep the approved version live until told to swap.
