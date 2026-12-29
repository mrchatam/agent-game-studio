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

## Inputs

- Controller/input hardware to test on
- Genre feel profile and reference games
- Current movement/combat constants
- Polish on/off toggle for bare-metal testing

## Procedure

1. Tune bare response first with all polish off. Juice masks sluggish input; it never cures it. If it does not feel crisp naked, fix input/response before particles.
2. Movement forgiveness starting points (tune in hand): coyote time 100–150 ms; jump buffer 80–100 ms, combat buffer ~150 ms; variable jump hold ~200 ms with fall gravity >1x; apex hang ~0.5x gravity in a narrow velocity band while held; corner correction 1/8–1/2 tile toward travel direction only; top speed in 50–100 ms, air control ~0.65x ground, asymmetric turn acceleration.
3. Derive jump kinematics from designer targets (height, time-to-apex) instead of raw impulses; reset downward velocity on jump so springs/double jumps stay consistent. Zero the coyote timer on jump to prevent accidental double jumps; tune in seconds, not frames.
4. Attack framing: player startup brief (~35 ms) so buttons feel instant; enemy startup beyond ~200 ms so attacks are reactable, not guessed; active frames matched to movement speed; meaningful recovery so whiffs cost something.
5. Impact stack in phase: hitstop 40–60 ms light / 80–120 ms heavy (micro ~20 ms for rapid fire), 1–3 frame white hit flash, target vibration decaying, impact audio on the frozen frame, knockback released after hitstop. Use unscaled timers when touching global time scale.
6. Camera: trauma-based shake — accumulate trauma 0–1, decay linearly, intensity = trauma^2 or trauma^3, smooth noise ~20 Hz; translation+rotation in 2D, rotation only in 3D; directional kick opposite recoil. Ship a 0–100% shake slider.
7. Squash/stretch on visuals only, never colliders; volume-preserving; respect material metaphor (organic deforms, stone does not).
8. Player-favoring fairness: shrink player hurtbox inside the sprite, extend weapon hitbox slightly past the visual, mercy i-frames after hits, last-HP protection, enemies miss opening/off-screen shots. Bounded dynamic difficulty: clamp adaptive rank in mode bands, modulate encounter frequency/drops rather than cheating physics, disable hidden adaptation in ranked/mastery modes.
9. Expose live debug sliders for every constant with JSON preset export; deterministic headless tests assert grace/buffer/corner windows tick by tick; human controller pass makes the final call.

## Outputs

- Tuned constant set with before/after values
- Debug slider panel + exported preset
- Headless forgiveness-window test results
- Human tactile pass notes

## Quality bar

- Bare-metal (no juice) movement already feels crisp
- Enemy attacks reactable (>200 ms telegraph) and readable in shape
- Shake/flash accessibility controls shipped

## Common failures

- Juicing over bad response.
- Symmetric accel/decel (slippery momentum).
- Detectable rubber-banding punishing good play.
- Tuning constants in frames, breaking at other tick rates.

Governed by `AGENTS.md` in this kit: budgets before systems, single writer + isolated evaluator, verify the exact deliverable, human approval for outward actions.
