# Playbook: Prototype to Vertical Slice

## Goal

Prove 5–10 representative minutes at final quality, on target hardware, with real systems.

## Entry criteria

- Prototype passed kickoff gate
- Budgets pinned
- Art/audio direction drafted

## Steps

1. Graybox the slice space to locked character metrics (jump arc, clear distance, camera height) before final art.
2. Build the slice with production systems only — no scripted fakery. Include gameplay, UI, audio, failure/recovery, one hero prop, one enemy, one environment kit, one UI frame.
3. Teach in play inside the slice: one mechanic at a time, calm introduction, then combination.
4. Wire deterministic tests: unit tier, headless bot tier, target-hardware perf tier.
5. Weekly silent playtests; convert confusion into spec updates.
6. Record a 30-second self-explanatory clip: hook, loop, tension, payoff readable without narration.
7. Score the 50-point audit (checklists/game-feel-retention-audit.md); remediate every 0 before expanding scope.
8. Cut roughly one-third of planned full-game scope using measured slice velocity; update production plan and risk register.

## Exit criteria

- Audit ≥35/50 with no unowned zeros
- p95 frame time within budget on target hardware
- 30-second clip passes blind viewing
- Revised scope fits measured velocity

## Artifacts

- Vertical slice build
- Slice plan vs actuals
- Audit score sheet
- Clip
- Cut list

Governed by `AGENTS.md`: budgets before systems, isolated evaluation, human approval for outward actions.
