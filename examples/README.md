# Examples

Worked examples of applying this kit. Examples are illustrative, not
templates to copy blindly: budgets, mechanics, and numbers must be re-derived
for your game.

- [emberdeep-mechanics-map.md](emberdeep-mechanics-map.md) — mapping the
  20-mechanic catalog onto a browser dungeon crawler: what is in, what is
  missing, and the top additions, with budget and teaching notes.
- [emberdeep-audit-loop/](emberdeep-audit-loop/README.md) — three real
  50-point audits of a shipped browser game (32 → 30 → 34) with a verified
  fix round after each: method, why the score dipped, and lessons.
- [example-audit.json](example-audit.json) — a filled 50-point audit input
  for `tools/audit_score.py`:

  ```bash
  python3 tools/audit_score.py examples/example-audit.json
  ```
