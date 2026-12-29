---
name: web-game-development
description: Build and verify HTML5/browser games (Canvas, Phaser, Three.js-class) with strict performance, density, and pacing budgets. Use for browser prototypes, web exports, and single-file deliverables.
---

# Web Game Development

## When to use

- Building a browser game or prototype
- Verifying a single-file/static deliverable
- Automating browser playtests/screenshots
- Fixing blank-screen or performance failures

## Inputs

- Target: single file, static site, or portal submission (with its gates listed separately)
- Budgets: frame time, active entities, density per area, new mechanics at once
- Input model (keyboard/mouse/touch/gamepad)
- Offline/file-size constraints if any

## Procedure

1. Set budgets before systems: cap frame time and active entities; cap enemies/traps/props/loot per area; cap new mechanics introduced at once. Start sparse, ramp with progress.
2. Architecture for determinism and testability: fixed-timestep simulation, seeded RNG, and a small telemetry hook (e.g. a window-level game-state object + plain HTML status element) so automated drivers can assert exact state despite canvas being an opaque DOM node.
3. Render/update only what is active near the player; pre-render static layers; pool effects; quality scaler sheds effects before playability. Generate/load areas on demand.
4. Teach in play: one prompt at a time, gated on the action being done; move first, attack at first weak enemy, dodge at first telegraphed attack; currency/shops/secrets later. Skippable; never front-load a controls wall.
5. Readable state: danger drawn in the shape of the attack; progression/damage visible on the character; rewards inside containers that make sense; secrets discoverable from clues, not labels; stats open routes with more than one solution and no soft locks.
6. Audio from the first playable: start on user gesture, layer with intensity, mute reachable.
7. Verify the exact deliverable file/build: open it, check console errors, non-blank first screen, input through tutorial and first fight, stated controls. Screenshot from this version and judge density/readability before presenting.
8. Measure frame time in the densest allowed scene; report numbers before/after fixes.
9. Browser automation (Playwright-class) is for iteration and evidence, not self-graded release approval; pair with human/isolated-evaluator play.

## Outputs

- Playable build/file exactly as delivered
- Measured frame-time and density numbers
- Screenshots proven from this version
- Controls + known-untested list

## Quality bar

- Exact deliverable plays with zero console errors
- Densest scene within frame budget
- Tutorial teaches by doing, one step at a time

## Common failures

- Presenting source modules instead of the bundled file (blank screen ships).
- Cramming systems until the screen is unreadable and slow.
- Rectangles/labels instead of recognizable art and danger shapes.
- Music/sound bolted on after the fact.

Governed by `AGENTS.md` in this kit: budgets before systems, single writer + isolated evaluator, verify the exact deliverable, human approval for outward actions.
