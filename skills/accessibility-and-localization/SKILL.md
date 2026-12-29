---
name: accessibility-and-localization
description: Ship accessibility and localization as part of done: remapping, sensory controls, dual-channel cues, string discipline. Use when building UI/input, preparing launch, or adding languages.
---

# Accessibility And Localization

## When to use

- Building input/UI systems
- Pre-launch accessibility pass
- Adding languages or planning localization
- Responding to player accessibility feedback

## Inputs

- Input devices supported
- Target languages and text-expansion expectations
- Platform accessibility requirements (verify current)
- UI framework constraints

## Procedure

1. Inputs: fully remappable controls, hold/toggle alternatives, sensitivity and dead-zone settings, no required simultaneous-press gymnastics without alternatives.
2. Sensory controls: screen-shake scalar 0–100%, flash reduction/disable (≤3 full-screen flashes/sec), FOV options in 3D, subtitle size/background options, colorblind-safe palettes that do not rely on hue alone.
3. Dual-channel cues: every critical audio cue has a visual equivalent and vice versa (directional hit indicators, visual telegraphs in the shape of danger, captions for meaningful sounds).
4. Difficulty and assist: player-steered mastery tiers or bounded assists that do not punish optimal play; assist options framed without stigma; tutorials skippable and re-playable.
5. Text discipline from day one: no hardcoded strings, line IDs on all dialogue/UI, string tables, plural/gender handling, font coverage for target scripts, UI layouts that survive ~30–40% text expansion and RTL if targeted.
6. Localization workflow: context notes for translators (who speaks, to whom, where), glossary for names/terms, in-context screenshot review, native-speaker QA pass; machine translation only with human review for shipped text, disclosed where required.
7. Test with the checklist (checklists/accessibility-checklist.md) on the exact build, including keyboard-only and controller-only completion of the first session.

## Outputs

- Accessibility settings implemented and tested
- String-table discipline verified (zero hardcoded UI text)
- Localization plan with glossary and QA steps

## Quality bar

- First session completable keyboard-only and controller-only
- Shake/flash/subtitle controls functional
- UI survives text expansion without clipping

## Common failures

- Accessibility as a post-launch patch promise.
- Color-only information encoding.
- Hardcoded strings discovered at localization time.
- Assist modes that lock players out of content or achievements punitively.

Governed by `AGENTS.md` in this kit: budgets before systems, single writer + isolated evaluator, verify the exact deliverable, human approval for outward actions.
