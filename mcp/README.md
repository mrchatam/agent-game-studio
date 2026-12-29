# MCP Bridge Config Templates

Example configurations only — **not active configs**. Adapt server names,
commands, and tool filters to your pinned engine/bridge versions and verify
against current bridge documentation before use.

Safety rules (AGENTS.md section 10):

- MCP bridges are code execution with your OS privileges. Filter toolsets to
  the minimum; deny arbitrary-exec tools by default.
- Bind localhost only. Never expose an unauthenticated bridge to a network.
- No secrets in committed configs; local overrides stay gitignored.
- Prefer the engine CLI when your harness has a shell; use MCP for GUI
  clients, micro-inspection, or per-tool approval gates.
- Build community bridges from source when packaged releases lag security
  fixes; pin versions and record them in the project AGENTS.md.

Files: `unity.json.example`, `unreal.json.example`, `godot.json.example`,
`blender.json.example`, `playwright.json.example`.
