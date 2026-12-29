# 50-Point Game Feel and Retention Audit

Score each of 25 items: **0** = fail/missing, **1** = partial/needs tuning,
**2** = production pass. Maximum 50. An isolated evaluator grades objective
rows; a human design lead grades subjective feel/narrative rows. Adapted and
paraphrased from the research handbook rubric (see `research/handbook-notes.md`).

**Milestone gates:** 44-50 ready for public demo/festival; 35-43 internal
milestone pass (remediate every 0 before expanding scope); below 35 pause
content production and fix the core loop.

Score programmatically with `tools/audit_score.py` (JSON input keyed by item id).

## First 60 Seconds: Onboarding and Hook Clarity (10 points)

| # | Criterion | Pass threshold (score 2) | Verification | Score |
| --- | --- | --- | --- | --- |
| 1 | Time to core play | Player controls the core verb within 60 s of launch; no forced login/settings walls | Stopwatch / FTUE telemetry |  |
| 2 | Time to first payoff | First unmistakable win or 'this is fun' beat within 90 s | Silent playtest observation |  |
| 3 | Teach by doing | Geometry teaches verbs safely, one decision per screen, no tutorial prose walls | FTUE step drop-off funnel |  |
| 4 | Veteran respect | Tutorial skippable/branching; defaults are the optimal experience | Manual QA |  |
| 5 | Hook readability | First 5 s of gameplay clip show core verb + HUD; capsule legible at 120x45 px and signals genre | Blind viewer test + shrink audit |  |

## Core Feel and Mechanical Forgiveness (10 points)

| # | Criterion | Pass threshold (score 2) | Verification | Score |
| --- | --- | --- | --- | --- |
| 6 | Bare-metal response | With polish off, movement/aim is crisp, asymmetric, negligible input lag | Polish-off controller test |  |
| 7 | Forgiveness windows | Genre-appropriate assists verified: coyote 100-150 ms, buffers 80-150 ms, corner correction, layered aim assist | Headless tick-by-tick bot test |  |
| 8 | Impact framing | Startup/active/recovery cadence; hitstop 40-120 ms; hit flash; trauma-based shake (rotation-only in 3D) | Frame-step capture + playtest |  |
| 9 | Player-favoring fairness | Hurtbox/hitbox asymmetry favors player; mercy i-frames; enemy telegraphs reactable (>200 ms) | Collider overlay + frame data |  |
| 10 | Non-fatiguing audio | Frequent SFX have 3-5 variants, pitch/volume variation; voice ducks music; -3 to -6 dBFS headroom | Audio profiler + muted A/B |  |

## Loop Depth and Progression Pacing (10 points)

| # | Criterion | Pass threshold (score 2) | Verification | Score |
| --- | --- | --- | --- | --- |
| 11 | Nested loops | Second-to-second verb, session goal, and macro goal all legible and motivating | Design + session-length review |  |
| 12 | Staggered loops, real closure | At least two goals advance concurrently; every opened loop has a satisfying done-state | Playtest session audit |  |
| 13 | Tension-release pacing | Build/peak/fade/relax rhythm; no flat fatigue or aimless dead air | Intensity/death heatmap |  |
| 14 | Flow and skill tiers | Challenge scales with skill; player-steered mastery tiers or bounded adaptation | Win-rate by cohort |  |
| 15 | Hardware envelope | Target FPS held (p95 in budget) on weakest supported hardware; demo holds attention and converts | Hardware profiler + store data |  |

## Narrative and Ludonarrative Cohesion (10 points)

| # | Criterion | Pass threshold (score 2) | Verification | Score |
| --- | --- | --- | --- | --- |
| 16 | Ludonarrative alignment | Mechanics, economy, camera, UI, failure states reinforce the theme | Design critique vs theme brief |  |
| 17 | Lock before key | Players understand why a reward matters before earning it; no unexplained loot dumps | Silent playtest think-aloud |  |
| 18 | Environmental storytelling | Key spaces stage routine-vs-break clues (props/damage/layout/light-sound), 3+ clues per conclusion | Level walkthrough without UI text |  |
| 19 | Agency-respecting dialogue | Choices map to intent (accept/reject/deflect), skip trapdoors exist, learned questions retire | Script graph audit + linter |  |
| 20 | Reactive barks | Priority tiers/specificity scoring; variation tables exhaust before repeating | Bark log + long playtest |  |

## Retention Ethics, Accessibility, and Storefront Integrity (10 points)

| # | Criterion | Pass threshold (score 2) | Verification | Score |
| --- | --- | --- | --- | --- |
| 21 | No coercive dark patterns | No appointment timers, punitive FOMO, monetized QoL, currency traps, or paid random boxes for minors | Monetization/compliance audit |  |
| 22 | Consent and legal compliance | Multi-step purchase confirmation, real-money equivalents, age/regional rules respected | Purchase-flow QA |  |
| 23 | Accessibility controls | Shake slider, flash compliance + toggle, remappable inputs, dual-channel cues | Accessibility QA pass |  |
| 24 | Provenance and disclosure | Every AI-assisted asset human-QA'd, ledger-logged with valid licence, disclosed accurately | Pre-ship provenance audit |  |
| 25 | Store promise fidelity | Screenshots/tags/trailer honestly match opening 15 minutes; refund risk healthy | Store page vs build side-by-side |  |

## Score sheet

- Total: __ / 50
- Zeros and owners:
- Gate verdict:
