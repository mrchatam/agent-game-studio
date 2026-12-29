---
name: engine-bridges-mcp
description: Wire an agent to a game engine safely via CLI or MCP bridge with tool filtering, localhost binding, and guard hooks. Use when setting up Unity/Unreal/Godot/Blender/web automation, or when an agent must inspect or mutate scenes.
---

# Engine Bridges Mcp

## When to use

- First-time engine automation setup
- Agent needs scene inspection/mutation or play-mode control
- Context is flooded by tool schemas
- Reviewing bridge security before wiring it in

## Inputs

- Engine and pinned version
- Harness in use (shell-capable or GUI-only)
- Tasks the bridge must support (inspect, mutate, test, screenshot)

## Procedure

1. Choose the lowest integration rung that closes the edit–compile–verify loop: (1) plain code + headless tests for pure logic; (2) engine CLI with structured output and exit codes (preferred default for shell-capable agents); (3) MCP bridge for GUI clients, frequent micro-inspection, or per-tool approval; (4) runtime socket/browser hook when the engine locks its GUI thread or renders an opaque canvas.
2. Filter toolsets aggressively (allow-lists/wildcards). Unfiltered bridges can expose 100+ tools and tens of thousands of schema tokens, and arbitrary-code-execution tools inherit full OS privileges.
3. Bind localhost only. Never expose an unauthenticated bridge to a network. Deny arbitrary-exec tools by default; approve per use.
4. Never hand-edit engine binaries or serialized scene graphs; route mutation through CLI/MCP/editor scripts in isolated branches.
5. Add guard hooks: block writes to engine caches/binaries, secrets, and destructive commands; parse engine output for errors even on exit code 0.
6. Pin versions; build community bridges from source when packaged releases lag security fixes; record bridge + version in the project AGENTS.md.
7. Verify the bridge with a smoke task (inspect scene, run one test, capture one screenshot) before trusting it with production edits.

## Outputs

- Wired bridge with filtered toolset and localhost binding
- Guard-hook/deny-list configuration
- Smoke-test evidence

## Quality bar

- Tool list is minimal and named in the project docs
- No network exposure, no secrets in config, no arbitrary-exec by default
- Scene mutation path is CLI/MCP/editor-script only

## Common failures

- Installing the biggest bridge first and filtering later (or never).
- Treating MCP as mandatory when a CLI would be faster and cheaper in tokens.
- Letting the agent edit scene YAML/binaries directly because 'it worked once'.
- Trusting exit code 0 without scanning output for script errors.

## Example configs

See `mcp/` in this kit for per-engine `.json.example` templates with
tool-filtering and localhost warnings. They are templates, not active
configs; adapt names/paths to your pinned versions and verify current
bridge documentation before use — tool names and flags drift between
releases.

Governed by `AGENTS.md` in this kit: budgets before systems, single writer + isolated evaluator, verify the exact deliverable, human approval for outward actions.
