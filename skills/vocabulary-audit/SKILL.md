---
name: vocabulary-audit
description: Grade a game against a 300-term industry vocabulary (HAVE/PARTIAL/MISSING/N/A with evidence) to find missing techniques by name. Use for breadth scans before planning polish, ports, or a quality pass.
---

# Vocabulary Audit

You can only prompt for what you can name. This skill feeds an agent (and
the human directing it) the domain vocabulary of game development, then
grades a project against it term by term, so missing techniques surface
as named, actionable gaps instead of vague "make it better" requests.

Vocabulary selection/arrangement after Ziwen (@ziwenxu_), published as
the MIT-licensed `game-audit` skill in the z-stack repository; see
`research/vocabulary-source.md`. Terms are standard industry labels.

## When to use

- Before planning a polish/quality pass: what techniques are absent?
- Onboarding an agent to an unfamiliar codebase or genre
- Comparing a build against shipped-game practice in its genre
- After a playtest says "feels off" but nobody can name why

## How it relates to the other audits

- **Vocabulary audit = breadth scan.** Hundreds of terms, graded present
  or absent with evidence. Finds unknown unknowns.
- **[50-point audit](../../checklists/game-feel-retention-audit.md) =
  depth score.** 25 weighted criteria, milestone gates. Judges how well
  the core loop works.
- Run vocabulary first to build the candidate list, then the 50-point
  audit to gate. A MISSING term is a candidate, not a defect: many terms
  are correctly N/A for a given genre, budget, or art direction.
- Findings feed [`game-feel-and-juice`](../game-feel-and-juice/SKILL.md)
  (constants for feel gaps) and
  [`playtesting-and-qa`](../playtesting-and-qa/SKILL.md) (verifying a
  claimed HAVE actually works in play).

## Procedure

1. **Scope the categories.** Pick the categories relevant to the game's
   genre/platform (a 2D web game rarely needs path tracing; a 3D
   lookdev pass does). Record skipped categories as out of scope, not
   MISSING.
2. **Grade every in-scope term** one of:
   - **HAVE** — implemented and working.
   - **PARTIAL** — present but weak, inconsistent, or untuned.
   - **MISSING** — applicable to this game, not implemented.
   - **N/A** — not applicable; one-line reason required (genre, budget,
     platform, deliberate design intent).
3. **Evidence or it didn't happen.** Every HAVE/PARTIAL cites `file:line`,
   a config constant, or an observed behavior in the exact build.
   "Probably handled by the engine" is MISSING until shown. This is the
   isolated-evaluator rule (`AGENTS.md` §2): grade from the artifact,
   not from the builder's memory.
4. **No edits during the audit.** The audit produces a report, not a
   diff. Fixing while grading contaminates the baseline and turns gaps
   into rationalizations.
5. **Triage into a roadmap.** Rank MISSING/PARTIAL by player-visible
   impact ÷ implementation cost within the budgets (`AGENTS.md` §4).
   Output the **top 3 changes** with the term each addresses, expected
   player-visible effect, and rough cost. The rest goes to a backlog
   list, not a guilt list.
6. **Re-audit after the fix round.** Same categories, same grading;
   report grade movement per term. A term moving MISSING → HAVE without
   new evidence is a reporting bug.

## Output format

```markdown
# Vocabulary audit — <game> <build/version> <date>
Scope: <categories in> · Out of scope: <categories + reason>
Counts: HAVE n · PARTIAL n · MISSING n · N/A n

## Top 3 changes
1. <term> — <gap> → <change> (impact/cost, evidence)
...

## Grades
### <Category>
- HAVE coyote time — player.gd:142, 120 ms
- PARTIAL hitstop — combat.gd:88, flat 30 ms all weapons
- MISSING input buffering — presses before landing are dropped (observed)
- N/A rollback netcode — single-player
```

## Term lists

Kit-relevant categories in full. Rendering/lookdev categories are
condensed to their head terms; the full list lives in the source
(see `research/vocabulary-source.md`).

### Game feel
Coyote time; jump buffering; input buffering; hitstop; impact frame;
screen shake/trauma; camera lead/look-ahead; camera damping/smoothing;
acceleration curves; deceleration/friction curves; air control; variable
jump height; apex hang/gravity modulation; fast fall; corner correction;
ledge forgiveness; step-up/step offset; slope handling; animation
cancelling; animation principles (anticipation, follow-through,
overshoot); squash and stretch; easing curves; root motion; motion
matching; inverse kinematics (IK)/foot planting; procedural animation;
ragdoll/active ragdoll; juice; feedback layering (sound+visual+haptic);
haptics/rumble; adaptive triggers; aim assist/magnetism; input dead
zones/response curves; turn rate/sensitivity curves;
readability/telegraphing; weight/heft; momentum preservation.

### Fun and motivation
Core loop; meta loop; flow; emergence; systemic design; affordance;
signifiers; discoverability/secrets; variable reward; intrinsic vs
extrinsic motivation; mastery curve; difficulty curve/pacing;
rubber-banding (difficulty); risk vs reward; meaningful choice; player
agency; player expression; sandbox/toybox; environmental storytelling;
ambient life; points-of-interest density; weenies/landmarks; golden
path; breadcrumbing; onboarding/FTUE; teach by doing; diegetic UI;
social presence; collections/completionism; daily rhythm/day-night
routines; photo mode; replayability.

### Responsiveness
Perceived latency; optimistic UI; graceful degradation; progressive
enhancement; skeleton screens/placeholders; instant feedback;
debounce/throttle; prefetching; loading masking (corridors, elevators,
fades).

### Interface
Progressive disclosure; information scent; visual hierarchy; Gestalt
principles; Fitts's law; Hick's law; recognition over recall;
consistency/standards; mental model; wayfinding; minimap/compass;
waypoints/markers; contextual prompts; focus states/controller
navigation; readable text at distance; safe area/overscan; accessibility
(remapping, subtitles, colour-blind modes, motion comfort);
localization.

### Responsiveness and multiplayer (incl. systems correctness/testing)
Client-side prediction; server reconciliation; rubber-banding (network);
entity interpolation; extrapolation/dead reckoning; lag
compensation/rewind; rollback netcode; authoritative server; tick rate;
snapshot compression/delta encoding; interest management/relevancy;
jitter buffer; clock synchronization; input-to-photon latency; bandwidth
budget; cheat resistance; systems correctness; liveness; deadlock
freedom; livelock; starvation; race conditions; linearizability;
serializability; eventual consistency; idempotency; atomicity;
determinism; fixed timestep; floating-point determinism; large-world
coordinates/origin rebasing; invariants; vacuously true; fuzzing;
property-based testing; golden/snapshot tests; regression gates.

### Performance
Frame budget; frame pacing; percentile frame times (p99/1% lows);
hitches/stutter; CPU-bound vs GPU-bound; bandwidth-bound/fill-rate-bound;
draw calls; state changes; instancing/batching; GPU-driven rendering;
indirect draws; LOD; HLOD; impostors; culling (frustum, occlusion,
distance, small-object); hierarchical Z-buffer (HZB); streaming; asset
compression; shader precompilation/pipeline cache; shader permutations;
register pressure/occupancy; async compute; time slicing/amortization;
job system/multithreading; data-oriented design/cache locality; memory
pools/allocation-free frames; dynamic resolution/upscaling; variable
rate shading (VRS); profiling/GPU timers; overdraw; thermal throttling.

### Audio
Spatial audio/HRTF; occlusion/obstruction; reverb zones/convolution
reverb; Doppler effect; ambience beds; randomized variation (pitch,
volume); audio LOD; adaptive/dynamic music; sound priority/voice
limiting.

### Production and quality
Kill switches/feature flags; A/B captures; blind review; reference
matching (photo targets); look development; telemetry/heatmaps;
playtesting; crash reporting; bisecting regressions; visual regression
testing.

### Rendering/lookdev (condensed — full list in source)
Light (PBR, linear colour, HDR, GI/path tracing, probes, IBL, caustics);
shadows and darkness (shadow maps/cascades, PCF/PCSS, contact shadows,
ambient occlusion); materials and surfaces (BRDF/GGX, clear coat, SSS,
Fresnel, normal/parallax mapping, decals, texel density); reflections
(SSR, ray-traced, planar, probes); sky/air/water (atmospheric
scattering, volumetric fog/clouds, FFT ocean, refraction); camera
(tone mapping, exposure, depth of field, motion blur, bloom, TAA/MSAA,
denoising, mip mapping); geometry and detail (virtualized geometry,
mesh shaders, transparency sorting, cloth, silhouette detail); nature
(foliage translucency, wind animation, procedural scattering, terrain
blending, erosion). Grade these only for 3D/lookdev-scoped audits;
otherwise record the whole block out of scope.

## Quality bar

- Every HAVE/PARTIAL backed by `file:line` or observed behavior
- Every N/A has a reason; skipped categories declared, not silently absent
- Top 3 changes ranked by impact/cost within budgets
- Zero edits made during the audit itself

## Common failures

- Grading from memory/intent instead of the exact build.
- Treating MISSING as a defect list to clear rather than candidates to triage.
- Auditing rendering categories for a 2D game to inflate the gap count.
- Fixing while grading; baseline contaminated, movement unmeasurable.
- Vocabulary as decoration: terms named in prompts but never graded.

Governed by `AGENTS.md` in this kit: budgets before systems, single writer + isolated evaluator, verify the exact deliverable, human approval for outward actions.
