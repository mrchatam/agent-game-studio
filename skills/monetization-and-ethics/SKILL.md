---
name: monetization-and-ethics
description: Design monetization and retention that respect players and current regulation: no dark patterns, transparent pricing, honest disclosure. Use when choosing a business model, designing a store/pass, or auditing retention mechanics.
---

# Monetization And Ethics

## When to use

- Choosing premium vs free-to-play vs supporter model
- Designing store, battle pass, or currency systems
- Auditing retention loops for coercion
- Preparing age-rating/platform compliance

## Inputs

- Target audience including minors or not
- Regions of sale
- Platform policies (verify current)
- Core loop and session structure

## Procedure

1. Default to models that compound goodwill: premium price, expansions, supporter packs, cosmetic-only extras, battle passes without FOMO (unclaimed rewards roll into standard pools).
2. Ban list (AGENTS.md §9): paid random loot boxes aimed at minors, currency obfuscation, pay-to-skip engineered grind, monetized basic QoL, punitive streaks/appointment timers, value degradation, uncapped spending traps.
3. If any real-money purchase exists: deliberate multi-step confirmation, real-money equivalents displayed next to virtual currency, exact odds for any random element, verifiable parental consent where required, refunds/disputes never lock already-bought content.
4. Retention ethics: staggered open loops with genuine, visible closure (progress shown, done-states real). Manufactured incompleteness — frozen 90% bars, endless treadmills — borrows sessions at the cost of trust.
5. Reward schedules: continuous feedback for learning; intermittent delight anchored to mastery and discovery, not payment friction.
6. Regulation is a moving target: loot-box age ratings, regional bans for minors, and fairness legislation have tightened across the EU, Brazil, Australia, and US enforcement in recent years per research notes. Verify current rules per region/platform before designing the store; architect a transparent single-currency store early.
7. AI disclosure honesty: disclose player-facing generated content as the platform requires; quality-floor shipped assets; players punish visible carelessness.
8. Audit with checklists/game-feel-retention-audit.md items 21–24 and templates/asset-ledger.md before ship.
9. For specific retention systems (streaks, timers, passes, collections, social pull), use `skills/retention-tactics/SKILL.md`: each tactic's honest version, ethical line, and trust limit. This skill's ban list outranks any tactic there.

## Outputs

- Monetization design doc with ban-list audit
- Store flow QA evidence (consent, equivalents, odds)
- Regional/platform compliance notes with verification dates

## Quality bar

- Zero ban-list patterns present
- Prices understandable in real money at a glance
- Every retention loop has a real done-state

## Common failures

- Copying a predatory model because 'the genre does it'.
- Designing the store before checking regional rules.
- FOMO passes whose rewards vanish.
- Hiding odds or exchange rates in submenus.

Governed by `AGENTS.md` in this kit: budgets before systems, single writer + isolated evaluator, verify the exact deliverable, human approval for outward actions.
