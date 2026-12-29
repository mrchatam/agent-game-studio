---
name: unreal-development
description: Develop and verify Unreal Engine games with an agent despite binary .uasset storage: reflection/Python bridges, Blueprint discipline, Gauntlet/perf testing. Use for any Unreal feature, Blueprint, or build task.
---

# Unreal Development

## When to use

- Implementing Unreal gameplay (C++ or Blueprint)
- Inspecting/modifying Blueprints, materials, or levels via agent
- Setting up automated perf testing
- Multi-person/agent level work without lock wars

## Inputs

- Pinned Unreal version
- Bridge choice (editor Python, reflection/MCP plugin, commandlets)
- Target hardware and draw-call/material budgets
- Source-control model (Git LFS vs Perforce-style locking)

## Procedure

1. Accept the storage constraint: Blueprints, materials, animation graphs, widgets, and levels serialize into binary assets an agent cannot parse or diff from the filesystem. All mutation goes through a live editor plugin (reflection), editor Python, graph-schema queries, or headless commandlets.
2. Keep gameplay logic that agents must reason about in C++ or data assets where possible; use Blueprints for wiring and tuning, with naming and folder contracts.
3. Filter bridge toolsets to a lean set; unfiltered Unreal bridges can emit enormous tool schemas. Localhost only, no auth layer assumed, arbitrary-exec denied by default.
4. Use One File Per Actor-style external actor storage so designers/agents edit actors in parallel without locking whole maps; pair with server-enforced locks for binary assets in larger teams.
5. Budget rendering: cap draw calls and unique shader materials for the target tier (previous-gen console baselines often budget ~2,000–3,000 draw calls); avoid material-count sprawl straining the render thread.
6. Automate verification: Gauntlet-style automation, sequence flythrough perf tests, missed-vsync and memory metrics, trace capture. Note that some perf tooling assumes source builds/code projects — verify against your setup.
7. Shader work is surgical: capture frames (e.g. RenderDoc-class tools), patch by line offset, never blind-rewrite shader files on a compile error.
8. Play the exact packaged build on target hardware; screenshot; check logs for errors the exit code hides.

## Outputs

- Feature in a playable build via bridge/editor path
- Perf report (frame time, draw calls, materials, memory)
- Screenshots from the exact build

## Quality bar

- No direct .uasset/.umap filesystem edits, ever
- Draw-call/material budgets met on target hardware
- Blueprint graphs inspectable via bridge queries, not guesswork

## Common failures

- Asking the agent to 'just edit the Blueprint file'.
- Unfiltered bridge toolsets overflowing context.
- Parallel cold builds ignoring shader-compile cost.
- Full-file shader rewrites destroying valid math.

Governed by `AGENTS.md` in this kit: budgets before systems, single writer + isolated evaluator, verify the exact deliverable, human approval for outward actions.
