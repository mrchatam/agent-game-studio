---
name: playtesting-and-qa
description: Run silent playtests, deterministic bot tests, and bug triage that produce evidence instead of opinions. Use for weekly playtests, pre-demo QA, balance checks, or verifying any build.
---

# Playtesting And Qa

## When to use

- Weekly playtest cadence
- Pre-demo/pre-launch QA pass
- Balance or onboarding questions
- Verifying a fix or a new build

## Inputs

- Exact build to test (version-marked)
- Test questions written before the session
- Telemetry/logging available
- Known design-intent list (deliberate behaviors not to flag as bugs)

## Procedure

1. Three tiers: (1) pure-logic unit tests (math, clamps, loot tables, state transitions) in milliseconds; (2) headless deterministic playtests (fixed seed/timestep, scripted inputs, invariant assertions, frame/memory budgets); (3) target-hardware profiling + visual regression with blind rubric scoring.
2. Silent human playtests: give zero hints, watch hesitation and body language, diagnose pain, filter out testers' amateur design fixes. Players do not learn when stressed and do not look up — design accordingly.
3. Play from fresh start through normal progression. Label staged tests as staged; retest at intended level/gear before filing balance findings.
4. Check intent before flaw: deliberate design with bad communication gets a wording fix, not a system removal.
5. First-60-seconds audit: core play ≤60 s, first payoff ≤90 s, one decision per screen, teach by doing, skippable for veterans, no login/settings walls.
6. Telemetry as evidence, not conclusion: passive run metrics, death heatmaps, FTUE funnel; keep rare high-joy synergies data alone would cut.
7. Bug reports with reproduction steps, build version, expected vs actual, severity; separate confirmed bugs, readability problems, design questions (templates/bug-report.md, templates/playtest-report.md).
8. Evaluator isolation: whoever built it does not score it in the same context; rubric sealed before viewing.

## Outputs

- Playtest report with timestamps and ranked findings
- Bug list with repro steps and severity
- Audit scores where a gate requires them
- Telemetry summary with interpretation caveats

## Quality bar

- Findings reproduce on the exact build named
- Staged vs normal-progression evidence clearly separated
- Every 0-scored audit item has an owner and a fix or a cut

## Common failures

- Hinting during tests, then reporting the game teaches well.
- Self-grading in the producing context.
- Filing staged-setup artifacts as balance bugs.
- Treating polite post-test praise as data.

Governed by `AGENTS.md` in this kit: budgets before systems, single writer + isolated evaluator, verify the exact deliverable, human approval for outward actions.
