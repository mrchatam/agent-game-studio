# Contributing

Thanks for improving the kit. It is plain Markdown plus Python 3
standard-library tools; there is nothing to install.

## Ground rules

- **Paraphrase, attribute, never copy.** Do not paste text or images from
  third-party sources (cards, handbooks, docs, store pages). Summarize in
  your own words and cite the source in `research/` or `NOTICE.md` as
  appropriate.
- **Flag unverified numbers.** Market/regulatory/tooling statistics must be
  marked as assumptions with a re-verification note, or backed by a primary
  source with date.
- **Actionable or it does not merge.** Skills/playbooks need concrete steps,
  inputs, outputs, quality bars, and failure modes an agent with no other
  context can execute.
- **No secrets, no personal data, no local paths.** Example configs use
  placeholders only.
- **Keep AGENTS.md supreme.** Process/ethics/approval changes go there first;
  skills must not contradict it.

## Adding a skill

Create `skills/<name>/SKILL.md` with frontmatter:

```markdown
---
name: <name>
description: <capability>. Use when <trigger>.
---
```

Directory name must match frontmatter `name`. Follow the section shape of
existing skills (When to use / Inputs / Procedure / Outputs / Quality bar /
Common failures).

## Before opening a PR

```bash
python3 tools/validate_repo.py
python3 -m unittest discover -s tools/tests -v
```

Both must pass. Update `CHANGELOG.md` under Unreleased.
