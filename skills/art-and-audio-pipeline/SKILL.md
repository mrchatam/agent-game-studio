---
name: art-and-audio-pipeline
description: Direct art and audio production with agents: style, asset generation/cleanup, licensing ledger, adaptive audio, and readability QA. Use when creating/importing assets, setting visual direction, or mixing game audio.
---

# Art And Audio Pipeline

## When to use

- Setting visual/audio direction
- Generating or importing 2D/3D assets, voice, music, SFX
- Cleaning up generated meshes/sprites for production
- Auditing asset licences before ship

## Inputs

- Style references and target mood (traits, not copies)
- Poly/texture/voice budgets per platform
- Asset ledger (templates/asset-ledger.md)
- Disclosure requirements of target store

## Procedure

1. Extract transferable traits from references (silhouette, palette, lighting) into original designs. Never copy named characters or a commercial game's art.
2. Use generative tools where they are strong: concepting, secondary props/set dressing, prototype audio, ambient barks. Hero identity assets and bespoke animation still need authored work and heavy cleanup.
3. Mandatory cleanup pass for generated 3D: real-world scale, base pivot, applied transforms, floating-island removal, retopology/LODs, collision setup, standard export (glTF-class). Verify with multi-angle + wireframe renders; fix base geometry before shader tweaks.
4. Pixel/2D: strict grid, palette locking, nearest-neighbor export, frame-consistency checks; general image models drift across frames — touch up by hand.
5. Voice: audit every line, normalize loudness (about -16 LUFS as a starting point), integrate via middleware; consent/disclosure rules apply to voice replicas — verify current union/platform/regional rules before use.
6. Music/SFX: finish in a DAW/middleware; layered impacts (transient/body/tail/sweetener), 3–5 variants in avoid-repeat containers, pitch ±2 semitones and volume ±1–1.5 dB randomization, voice-ducking, -3 to -6 dBFS headroom, capped simultaneous voices.
7. Log every asset in the ledger at creation: source, tool, plan/tier at generation, date, licence, attribution duty, jurisdiction exclusions, disclosure flag. Free tiers often restrict commercial use or require attribution; some models exclude regions. Verify the licence that applied when the asset was made.
8. Readability QA: silhouette contrast, danger shapes, UI contrast, capsule shrink test (legible at ~120×45 px). Blind-score renders in an isolated context.

## Outputs

- Style guide with palette/silhouette/lighting rules
- Cleaned, budgeted assets with ledger entries
- Mixed audio with loudness evidence
- Readability/capsule test results

## Quality bar

- Zero assets with unknown licence
- Assets within poly/texture/voice budgets
- Game state readable at gameplay distance and thumbnail size

## Common failures

- Shipping raw generated output (extra fingers, flat voices, broken topology).
- Assuming a paid tier today retroactively licences yesterday's free-tier asset.
- Copying a reference game's look instead of extracting traits.
- Identical SFX repetition players spot within three plays.

Governed by `AGENTS.md` in this kit: budgets before systems, single writer + isolated evaluator, verify the exact deliverable, human approval for outward actions.
