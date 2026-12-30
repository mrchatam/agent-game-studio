---
name: retention-tactics
description: Design retention systems (streaks, timers, passes, collections, social pull) on the honest side of their ethical line. Use when adding return-visit mechanics, auditing a live game's retention, or deciding whether a proven mobile tactic belongs in your game.
---

# Retention Tactics

## When to use

- Adding systems whose job is bringing players back: streaks, timers,
  collections, passes, clan/social obligations, comeback hooks
- Auditing an existing game's retention for coercion before it costs trust
- Evaluating a "proven" mobile tactic someone wants copied into the game

## Framing: fun vs retention

`game-design-mechanics` covers why a session is fun. This skill covers why
a player returns tomorrow — a different layer, with different failure modes.
Fun mechanics fail by boring people; retention mechanics fail by pressuring
them, and pressure compounds into churn, refunds, and reputation damage.

Source: 20 retention-tactic cards by Jacob Rodri (@jacobrodri_), paraphrased
in our own words; see `research/retention-source.md` for attribution. Eight
of the twenty overlap the Gogna fun-mechanics catalog (noted per tactic —
build those from `game-design-mechanics`, this skill only adds the retention
angle and the ethical line). Eleven are a retention/monetization layer the
fun catalog does not cover, and one is a social variant of Race Your Ghost.

Notably, the source cards state their own trust limits (show the odds, never
fake a countdown, keep the small option). The ethical line below is mostly
about which side of each card's own warning you build on. Where a tactic
collides with the ban list in `monetization-and-ethics` / AGENTS.md §9, the
ban list wins.

## Decision rule

1. **Default to the honest version** of every tactic below. It is the only
   version an agent may implement on its own authority.
2. **Banned versions require explicit human direction** naming the tactic
   and the pressure involved, plus player-facing disclosure where the
   pressure touches money or odds. "The genre does it" is not direction.
3. **Audit before shipping**: score any new retention system against
   `checklists/game-feel-retention-audit.md` item 21 (no coercive dark
   patterns) and items 22–24; a 0 on item 21 blocks release.
4. **Watch the right metrics**: return rate *and* churn-after-pressure
   (sessions ending right after a streak loss, timer wall, or paywall ask),
   refund and complaint signals, notification opt-out rate. A tactic that
   lifts returns while lifting churn-after-pressure is borrowing, not
   earning. (No benchmark numbers are given here on purpose — measure your
   own baseline before and after.)
5. Every opened loop needs a real done-state: progress shown, closure
   reachable, nothing frozen at 90% forever.

## The 20 tactics

Format: tactic (example) — why it retains · honest build · ethical line ·
trust limit from the source card.

### Overlap with the fun-mechanics catalog (build from game-design-mechanics)

1. **Risk and Reward** (Coin Master) — voluntarily raising the stake makes
   wins feel earned · multiplier beside the main action, small option always
   present, cost and prize scale together and are both shown pre-tap ·
   **line:** gambling-adjacent — never sell the stake currency in obfuscated
   bundles, never aim stake-raising at minors, cap session spend ·
   trust limit: hiding the true cost is the named mistake.
2. **So Close** (Candy Crush Saga) — a visible near-miss pulls harder than a
   win · lose screen names exactly what was missing, board stays visible,
   any continue is small, priced in real-money terms, and sized to finish ·
   **line:** never engineer or fake near-misses to sell continues; difficulty
   tuned so failures land just short *in order to* monetize the rescue is a
   dark pattern · trust limit: a faked near-miss destroys trust.
3. **The Surprise Reward** (Brawl Stars) — unknown contents in an identical
   container drive the next open · no empty boxes, top tier genuinely rare,
   reveal can climb, odds displayed in the UI ·
   **line:** paid random boxes aimed at minors are banned outright; hidden
   odds are banned for everyone · trust limit: always show the odds.
13. **Instant Retry** (Geometry Dash) — restarting before frustration lands
    turns failure into one more attempt · sub-second restart, no menus,
    attempt counter turns failure into a story ·
    **line:** none of substance — this is the honest end of the spectrum;
    do not insert ads or energy costs between attempts ·
    trust limit: an ad after every fail is the named mistake.
14. **The Combo** (Fruit Ninja) — disproportionate pay for one bold action
    pushes showy risk over safe play (single-action variant of the Combo
    Meter) · clear threshold, obvious payout jump, loud celebration ·
    **line:** keep combo rewards in score/mastery, not purchasable
    multipliers · trust limit: rewarding safe play equally kills the risk.
15. **Pick One of Three** (Archero) — the road not taken fuels the next run ·
    exactly three genuinely tempting, playstyle-changing options, game
    pauses for the choice · **line:** paid rerolls that fish for power are
    a spending trap; if rerolls exist, earn them in play ·
    trust limit: one always-best option makes the choice fake.
16. **Synergy** (Survivor.io) — a hidden evolution inside two ordinary
    upgrades makes discovery drive repeat runs · one half looks weak,
    discovery pays off with new name/look/power, found-pairs list shows
    gaps · **line:** do not sell the missing half of a pair; discovery
    must stay earnable · trust limit: over-balancing the payoff.
19. **The Power Spike** (Subway Surfers) — a brief unstoppable window after
    struggle is the feeling players chase · pressure first, rules flip,
    short duration, end-warning before it expires ·
    **line:** selling the spike as a consumable turns a high into a toll;
    earn it in play · trust limit: too frequent and it feels normal.

### Social variant

18. **The Name Above You** (Doodle Jump) — a named rival just ahead is a
    reachable target; social variant of Race Your Ghost · score markers in
    the world, always surface the next reachable name, celebrate passing ·
    **line:** real players' names only with consent/opt-out; never fabricate
    rivals or fake "a friend beat you" notifications ·
    trust limit: a top-10 nobody can reach motivates no one.

### Retention/monetization layer (new vs the fun catalog)

4. **The Win Streak** (Royal Match) — stacking bonuses per consecutive win
   until players play to protect the streak · reward from the second win,
   bonuses stack into real power, show what a loss would cost ·
   **line:** streak-loss pressure — the game must stay fully playable
   without the streak; never sell streak protection as the only way to
   keep earned power · trust limit: one loss ending the session.
5. **Stop Them Early** (Gardenscapes) — lives/energy caps cut players off
   while still enjoying it, manufacturing the return ·
   **honest version:** generous session length, only losses cost lives,
   exact refill countdown, never gate the first session ·
   **line:** energy gates are appointment coercion (AGENTS.md §9) when the
   cap exists to sell refills; a cap that only paces, with no paid refill,
   is the defensible form · trust limit: hook first, limit later.
6. **Come Back Later** (Hay Day) — tasks that finish while away make
   leaving part of the loop · several wait lengths the player chooses
   around their day, something ready on return, one notification ·
   **line:** never punish lateness (no spoiled crops, no decayed rewards);
   timers that exist to sell speed-ups are pay-to-skip grind ·
   trust limit: punishing lateness is the named mistake.
7. **The Daily Streak** (Wordle) — a consecutive-days counter players
   eventually serve for its own sake · tiny daily ask, streak shown after
   every game, all-time record kept as a target ·
   **line:** punitive streaks are banned — a missed day must not erase
   earned rewards or shame the player; offer a freeze/grace even though
   the source card omits one · trust limit: losing a long streak with no
   second chance is a known quit point.
8. **Revenge** (Monopoly GO) — named-attacker damage; anger returns players
   faster than gifts · attacker identified, one-tap payback, shields for
   fairness · **line:** anger-driven design — keep damage cosmetic/scratch
   level, shields earnable, opt-out for players who want none of it, never
   target lapsed players to provoke a return ·
   trust limit: a scratch brings them back, a disaster doesn't.
9. **The Guaranteed Prize** (Genshin Impact) — a pity cap makes each miss
   read as progress · hard cap, inspectable counter, persisted across
   sessions, odds shown · **line:** pity does not launder a banned box —
   paid random rewards for minors stay banned, and the cap must be
   reachable without uncapped spending · trust limit: hiding the odds.
10. **The Empty Slot** (Pokémon GO) — a collection shown with its holes
    itches to be completed · full set visible, seen-but-unowned as
    silhouettes, easy pieces before the long chase ·
    **line:** the final piece must be genuinely obtainable without paid
    randomness; manufactured incompleteness (frozen 90%) is banned ·
    trust limit: hope must be real.
11. **Gone Tomorrow** (Fortnite) — countdowns on desired items make players
    decide from loss, not need · daily rotation as a reason to open,
    time-left on the item, some items return ·
    **line:** punitive FOMO timers are banned (AGENTS.md §9) — rotation for
    freshness is fine, countdown pressure on paid items aimed at impulse
    purchase is not; never fake a countdown ·
    trust limit: a fake countdown spends all credibility.
12. **The Prize Behind Glass** (Clash Royale) — a battle pass where the
    paid row fills before purchase, so buying feels like unlocking what is
    already yours · free and paid rows side by side, paid row visibly
    filling · **line:** earn-then-paywall is pressure by design — the free
    row must be genuinely worthwhile, unclaimed paid rewards must not
    vanish at season end (roll into standard pools, per
    `monetization-and-ethics`), and the ask must not target minors ·
    trust limit: a boring empty free row means nobody reaches the good part.
17. **Don't Let Them Down** (Clash of Clans) — teammates depending on each
    player makes quitting friends harder than quitting a game · small job
    per member, shared deadline and outcome, visible participation ·
    **line:** social-obligation pressure — no punishment that makes members
    blame each other, no shaming absentees, leaving a clan must be free ·
    trust limit: team punishment that breeds blame empties clans.
20. **The Guilt Trip** (My Talking Tom) — a dependent character whose needs
    decay while you're gone; players return to help, not to play · a face,
    slow decay, each care action seconds long ·
    **line:** guilt needs are coercion when decay is tuned to anxiety or
    care is monetized; the character must never die, sicken irreversibly,
    or guilt-trip via notifications · trust limit: sad brings players
    back, dead makes them quit — stay well short of both.

## Outputs

- Retention design doc: per system, tactic used, honest-version spec,
  ethical line checked, ban-list audit result
- Metrics plan: return rate, churn-after-pressure, refund/complaint and
  opt-out signals, measured against a pre-change baseline
- Audit scores for items 21–24 with evidence

## Quality bar

- Zero banned versions present; every system on its honest side
- A player can stop playing for a month and return to no punishment
- Odds, costs, and countdowns are all literally true
- Retention lifts returns without lifting churn-after-pressure

## Common failures

- Copying a tactic's pressure without its trust limit.
- Treating pity/odds display as making a banned box acceptable.
- Measuring return rate only, and calling borrowed sessions growth.
- Letting "the genre does it" substitute for human direction on a banned
  version.

Governed by `AGENTS.md` in this kit: budgets before systems, single writer + isolated evaluator, verify the exact deliverable, human approval for outward actions.
