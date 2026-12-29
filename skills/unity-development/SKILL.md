---
name: unity-development
description: Develop and verify Unity games with an agent: CLI-first workflow, data-driven architecture, PlayMode/EditMode tests, and performance budgets. Use for any Unity feature, scene, or build task.
---

# Unity Development

## When to use

- Implementing Unity gameplay, UI, or tooling
- Scene/prefab work that must not corrupt references
- Setting up Unity tests or CI
- Profiling a Unity build

## Inputs

- Pinned Unity version and render pipeline
- Project AGENTS.md with build/test commands
- Feature spec with numerical targets
- Target hardware tier

## Procedure

1. Verify every API symbol against the pinned Unity version before emitting it; engine APIs rename across versions (e.g. physics velocity properties) and models trained on older corpora emit deprecated calls.
2. Prefer the Unity CLI / editor scripting for scene and prefab mutation; never hand-edit .unity/.prefab YAML. Validate merged scenes in-editor — clean text merges can still break GUIDs.
3. Architecture: data-driven assets (ScriptableObject-style variables/events/runtime sets) over singleton managers; scenes as clean slates; prefabs self-contained and testable. Avoid atomizing every field into micro-assets where a table fits; use native events on hot paths to avoid GC allocation.
4. Version control: visible meta files, force-text serialization, Git LFS for binaries, and a YAML merge driver if using Git. Each parallel worktree needs its own Library/ — budget disk and cold-import time; cap concurrent editors.
5. Tests in tiers: EditMode unit tests for pure logic; PlayMode tests for scene wiring; performance tests measuring frames with warmup, locked quality level, VSync off in CI. Render-dependent tests need a GPU runner; headless no-graphics mode breaks some pipeline features.
6. Profile on the weakest supported hardware early (handheld/Deck-class if targeted); pipeline choice (URP vs HDRP-class) is a budget decision made before content scales, not after.
7. Play the exact build; check console errors, first screen, tutorial, first fight; screenshot from this version.

## Outputs

- Working feature in a playable build
- Test results (EditMode/PlayMode/perf) with numbers
- Screenshots from the exact build

## Quality bar

- Zero deprecated-API compile churn; scenes validated in-editor
- p95 frame time within budget on target hardware
- No singleton-manager sprawl; data assets typed and inspectable

## Common failures

- Hand-editing scene YAML to 'save time'.
- Parallel agents sharing one project folder/Library.
- GC-allocating events in per-frame paths.
- Choosing the heavy render pipeline before profiling target hardware.

Governed by `AGENTS.md` in this kit: budgets before systems, single writer + isolated evaluator, verify the exact deliverable, human approval for outward actions.
