---
name: production-planning
description: Plan scope, milestones, budgets, and risk for a game project and sequence incoming requests against them. Use when starting a project, estimating a milestone, cutting scope, or when feature requests arrive mid-build.
---

# Production Planning

## When to use

- Kickoff of a new game or major update
- Milestone estimation or re-planning after a slice
- Scope exceeds team/agent capacity
- New requests arrive during a build

## Inputs

- Concept/pitch and target platforms
- Team/agent capacity and calendar constraints
- Engine choice and pinned version
- Known platform/contest gates (kept separate from owner requirements)

## Procedure

1. Write design pillars (≤3) and the core loop in one paragraph. Everything planned must serve a pillar or be cut.
2. Set the three budgets (performance, density, pacing) numerically before listing features.
3. Sequence by de-risking: mechanic-first prototype → graybox → vertical slice (5–10 min, representative) → alpha → beta → launch. Each stage answers one question (AGENTS.md §5).
4. Estimate from measured velocity, not hope: after the slice, cut roughly one-third of planned scope using actual build speed.
5. Maintain a risk register (templates/risk-register.md): top risks, trigger signals, mitigations, owners. Review at every gate.
6. When requests arrive mid-build, answer with sequencing: what lands now, what waits, cumulative budget impact, and a direct opinion with its constraint.
7. Keep a decision log; re-open decisions only with new evidence, recorded.

## Outputs

- Production plan with gates, dates/ranges, and exit evidence
- Budget sheet
- Risk register
- Cut list with reasons

## Quality bar

- Every milestone has exit evidence, not just a date
- Scope fits measured velocity with buffer for polish and QA
- Top 5 risks each have a mitigation and an owner

## Common failures

- Planning content volume before the core verb is fun.
- Fake vertical slice: scripted demo that production systems cannot reproduce.
- Folding every mid-build request into the current version.
- Estimating in features instead of in verified, playable increments.

Governed by `AGENTS.md` in this kit: budgets before systems, single writer + isolated evaluator, verify the exact deliverable, human approval for outward actions.
