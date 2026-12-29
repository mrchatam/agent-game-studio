---
name: godot-development
description: Develop and verify Godot 4 games with an agent: text scenes, headless CLI discipline, GUT/GdUnit tests, and version-pinned API checks. Use for any Godot feature, scene, or export task.
---

# Godot Development

## When to use

- Implementing Godot gameplay/UI
- Headless testing or CI for Godot
- Choosing/wiring a Godot MCP bridge
- Exporting builds for verification

## Inputs

- Pinned Godot version (exact patch)
- Renderer and physics engine choices recorded
- Test framework choice (GUT or GdUnit-class)
- Target platforms/exports

## Procedure

1. Exploit text scenes (.tscn/.tres) for inspection and diffs, but still mutate through editor/CLI paths when references could break; never edit the .godot/ cache or .uid files by hand.
2. Pin the version and verify APIs against it: models emit Godot 3 syntax in Godot 4 projects, and physics defaults differ by project age/version. If lookup returns no member, do not emit it.
3. Headless discipline: run the import step before CI tests so class caches exist; create test report folders beforehand (some runners exit 0 silently on missing dirs); always scan stdout/stderr for SCRIPT ERROR — some Godot versions exit 0 despite script errors.
4. Architecture: scenes own behavior, typed exported Resources hold reusable definitions, JSON/CSV for saves/modding/balance round-trips. Data-table tooling with typed row handles beats magic strings.
5. Bridge choice: zero-addon headless CLI wrappers (no screenshots/input injection) vs live editor/runtime bridges (input + frames). Build community bridges from source when packaged releases lag security fixes; use read-only modes for audit agents.
6. Deterministic playtests: fixed seed, fixed timestep, scripted inputs, invariant assertions; capture frames for visual regression.
7. Export and play the exact build (including web export if targeted); verify offline behavior and asset paths.

## Outputs

- Feature in a playable/exported build
- Headless test report with error-scan evidence
- Screenshots from the exact build

## Quality bar

- Zero SCRIPT ERROR lines in test output (checked, not assumed)
- API symbols verified against pinned version
- Export plays standalone with correct relative paths

## Common failures

- Trusting exit code 0.
- Godot 3 idioms in a Godot 4 project.
- Hand-editing caches/UIDs.
- Assuming physics engine defaults instead of recording them.

Governed by `AGENTS.md` in this kit: budgets before systems, single writer + isolated evaluator, verify the exact deliverable, human approval for outward actions.
