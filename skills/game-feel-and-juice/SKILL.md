---
name: game-feel-and-juice
description: Tune responsive controls and impact feel with measured constants: coyote time, buffering, hitstop, trauma shake, player-favoring fairness. Use when movement/combat feels stiff, floaty, unfair, or flat.
---

# Game Feel And Juice

## When to use

- Controls feel sluggish, slippery, or unresponsive
- Hits lack impact or readability
- Players call deaths unfair
- Adding polish/juice to a working prototype
- Auditing which feel techniques a build is missing (pair with
  [`vocabulary-audit`](../vocabulary-audit/SKILL.md) for the breadth scan)

## Inputs

- Controller/input hardware to test on
- Genre feel profile and reference games
- Current movement/combat constants
- Polish on/off toggle for bare-metal testing

## Starting constants (tune in hand, never laws)

Millisecond-based starting points, cross-checked against shipped-game
practice reported by Sulat AI & Tech News (2026-12-30; paraphrased, see
`research/game-feel-source.md`). Implement windows in milliseconds, not
frames, so they do not halve at 120 Hz. Player reaction time is roughly
250 ms; anything the player must react to must clear that with margin.

| Technique | Starting point | Notes |
| --- | --- | --- |
| Coyote time | 100 ms | Kit range 100–150 ms agrees; consume on jump so it cannot double as a second jump |
| Input buffering | 100 ms | Kit: jump 80–100 ms, combat ~150 ms; clear saved press on use, death, pause, level load |
| Fall gravity | 1.5× rise gravity | Same jump height, lands sooner; apex hang (~0.5× gravity near apex while held) coexists |
| Variable jump | Release keeps 40% upward speed | Only while rising; cutting on descent slows the fall |
| Dash refill | On landing, not cooldown | Visible state indicator (colour/icon) so players can plan |
| Hitstop | 50 ms normal / 100 ms heavy | Kit range 40–60 / 80–120 ms agrees; micro ~20 ms rapid fire; fast weapons need less |
| Layered impact sound | Crack ~10 ms + thump ~150 ms + echo ~300 ms | Keep echo tail short or busy fights bury important audio |
| Ghost health bar | Hold 200–300 ms, then drain | Demo used 600 ms; only the drawing lags, never the real HP |
| Animation cancel | Window opens ~50 ms after hit connects | Basics cancel freely, heavy specials only after hitting; cancel-everything removes risk |
| Player hurtbox | ≈ half the sprite | Exclude hair/capes/scarves; generous the other way for enemies/pickups; visible hits passing through reads as a bug |
| Enemy telegraph | ≥340 ms floor; ~600 ms big swing | Distinct pose per attack; kit floor >200 ms is the minimum, heavy attacks need more |
| Dodge i-frames | ~430 ms from roll start | Leave roll end exposed or players roll forever |
| Attack slots | 2 simultaneous attackers | Or budget points per enemy type (e.g. 12 total, soldier 4, troll 8); pick next attacker randomly, not queue order |
| Offscreen warning | ~670 ms arrow + forced wait | Directional arrows beat edge flashes (misread as damage); do not cancel offscreen attacks entirely |
| Last-chance health | Lethal hit leaves 1 HP + 1 s safety, once | Must be earned back through real recovery; small heals must not reset it |
| Bullet magnetism | 5° cone, line-of-sight required | Never through walls; disclose in competitive games |
| Pickup magnetism | ~2 hero widths, accelerating | Leave off for deliberately hard-to-reach pickups |
| Camera look-ahead | ~11% of screen width, eased | Snap-on-turn causes motion sickness; lerp, never teleport |
| Instant retry | Back in ≤0.5 s | Checkpoint never inside a live attack |

Where the kit already had constants (coyote, buffering, hitstop, hurtbox,
telegraphs, i-frames, last-HP), the reported shipped-game numbers agree;
the table pins the more specific value. New to the kit from this source:
layered impact sound, ghost health bar, cancel window, attack-slot
budgets, fair offscreen attacks, magnetism constants, camera look-ahead
values, dash-refill-on-landing.

## Procedure

1. Tune bare response first with all polish off. Juice masks sluggish input; it never cures it. If it does not feel crisp naked, fix input/response before particles.
2. Movement forgiveness from the constants table: coyote time, input buffering (pair them — late vs early presses), variable jump, fall gravity, apex hang, corner correction 1/8–1/2 tile toward travel direction only; top speed in 50–100 ms, air control ~0.65x ground, asymmetric turn acceleration.
3. Derive jump kinematics from designer targets (height, time-to-apex) instead of raw impulses; reset downward velocity on jump so springs/double jumps stay consistent. Zero the coyote timer on jump to prevent accidental double jumps; tune in seconds, not frames.
4. Attack framing: player startup brief (~35 ms) so buttons feel instant; enemy startup beyond the telegraph floor so attacks are reactable, not guessed; active frames matched to movement speed; meaningful recovery so whiffs cost something. Animation cancels: dodge interrupts a swing once the cancel window opens, so input never feels ignored — but heavy specials cancel only after connecting.
5. Impact stack in phase: hitstop, 1–3 frame white hit flash, target vibration decaying, layered impact audio (crack/thump/echo) on the frozen frame, knockback released after hitstop, ghost health bar showing combo total. Use unscaled timers when touching global time scale.
6. Camera: trauma-based shake — accumulate trauma 0–1, decay linearly, intensity = trauma^2 or trauma^3, smooth noise ~20 Hz; translation+rotation in 2D, rotation only in 3D; directional kick opposite recoil. Look-ahead eased toward facing. Ship a 0–100% shake slider.
7. Squash/stretch on visuals only, never colliders; volume-preserving; respect material metaphor (organic deforms, stone does not).
8. Player-favoring fairness: shrink player hurtbox inside the sprite, extend weapon hitbox slightly past the visual, mercy i-frames after hits, last-HP protection, attack slots so crowds threaten without dogpiling, offscreen arrows with forced wait, enemies miss opening shots. Bounded dynamic difficulty: clamp adaptive rank in mode bands, modulate encounter frequency/drops rather than cheating physics, disable hidden adaptation in ranked/mastery modes. Hidden help is fine solo; in competition, disclose it.
9. Teach, test, twist: introduce each mechanic three times — safe version where a mistake costs nothing, real danger, then one changed rule. Change only one thing in the twist or players cannot tell what beat them.
10. Expose live debug sliders for every constant with JSON preset export; deterministic headless tests assert grace/buffer/corner windows tick by tick; human controller pass makes the final call.

## Juice dosage

More juice is not better. A reported study (Dominic Kao, 3,018 players,
one action RPG at four juice levels, via Sulat) found both the plainest
and flashiest versions were played less, enjoyed less, and performed
worse than middle settings. One genre, reported second-hand — treat as a
warning to test dosage in your own game, not as a law. Add the
anti-"feeling cheated" set first (coyote + buffering, smaller hurtbox,
fast restarts); hitstop and sound after the game plays well without them,
because juice can hide a dull hit.

## Toggle-off ship checklist

- Toggle each feel trick off and play a minute; cut what you cannot feel.
- Verify every window at 30/60/120 fps (millisecond constants, not frames).
- Buffered inputs cleared on death, pause, and level load.
- Silent new-player test, watching for "I pressed jump!" moments.
- Muted pass and eyes-closed audio pass; each channel carries its share.
- Busiest scene with all effects on: hero still findable at a glance.
- Settings shipped for shake, flashes, and aim help (accessibility).

## Outputs

- Tuned constant set with before/after values
- Debug slider panel + exported preset
- Headless forgiveness-window test results
- Human tactile pass notes
- Toggle-off checklist results

## Quality bar

- Bare-metal (no juice) movement already feels crisp
- Enemy attacks reactable (telegraph above the floor) and readable in shape
- Shake/flash accessibility controls shipped
- Juice dosage tested, not maxed by default

## Common failures

- Juicing over bad response.
- Symmetric accel/decel (slippery momentum).
- Detectable rubber-banding punishing good play.
- Tuning constants in frames, breaking at other tick rates.
- Max-juice by default; dosage never tested.
- Ghost/delayed UI lagging the real game state (dead enemy still hits).
- Cancel-everything combat removing all risk from mashing.

Governed by `AGENTS.md` in this kit: budgets before systems, single writer + isolated evaluator, verify the exact deliverable, human approval for outward actions.
