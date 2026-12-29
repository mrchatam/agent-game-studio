---
name: performance-optimization
description: Profile and fix frame-time, draw-call, memory, and loading problems against explicit budgets on target hardware. Use when FPS drops, hitches appear, or a build must pass a hardware gate.
---

# Performance Optimization

## When to use

- Frame rate below target or hitching
- Pre-demo/pre-launch hardware gate
- Memory growth or long loads
- Choosing render pipeline/quality tiers

## Inputs

- Target hardware tier (weakest supported)
- Budgets: p95 frame time, draw calls, materials, memory
- Profiler captures from a stress route (densest allowed scene)
- Baseline numbers before changes

## Procedure

1. Measure first, in the densest scene the budgets allow, on target hardware — not the calm opening on a dev machine. Report p95/p99 frame time, 1% lows, and CPU vs draw vs GPU bottleneck.
2. Classify the bottleneck before optimizing: CPU simulation, draw-call/render-thread, GPU shading/fill, GC/allocation hitches, or loading/streaming. Each has a different fix; guessing wastes the budget.
3. Density discipline: cap active entities, enemies/traps/props per area; update/render only near the player; pool short-lived effects; pre-render static layers; spatial culling; effect caps; quality scaler sheds effects before playability.
4. Draw/material discipline: batch/instance repeated geometry, cap unique shader materials, share atlases; silent regressions often come from duplicate imports or per-frame raycasts added by an agent — diff asset counts and per-frame work in review.
5. Allocation discipline: no per-frame allocations in hot paths (events, strings, LINQ-style queries); pool projectiles/particles; watch memory climb over a long session, not a screenshot.
6. Fixed timestep with accumulator and frame-time clamp; render interpolation. Framerate-coupled physics creates bugs that look like performance problems.
7. CI gate: scripted stress route fails the change if p95 breaches budget or draw calls regress beyond baseline. Before/after table in every perf report.
8. Shader problems: capture frames with a graphics debugger; surgical patches; never blind full-file rewrites.

## Outputs

- Before/after perf table (p95, 1% low, draw calls, memory)
- Bottleneck classification with evidence
- CI budget gate result

## Quality bar

- p95 within budget on weakest supported hardware in densest scene
- No monotonic memory growth over a long session
- Regressions caught by CI, not by players

## Common failures

- Optimizing the opening scene and shipping the dense one unmeasured.
- Claiming 'feels faster' without numbers.
- Adding systems without frame/density cost accounting.
- Quality scaler that sheds playability before effects.

Governed by `AGENTS.md` in this kit: budgets before systems, single writer + isolated evaluator, verify the exact deliverable, human approval for outward actions.
