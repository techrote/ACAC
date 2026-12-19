# ACAC-007: Tune while generating art
**Design only. No provider dispatch, new local runs, CyberSand changes, or gallery publication.**

## Why this experiment
- [ACAC-005 baseline](ACAC-005-detail-first-baseline-analysis.md): Terra Free 46/48 native, 21/48 usable. Hosted NVIDIA Qwen 28/48 native, 17/48 usable. Among 28 jointly rendered size/replicate blocks, Qwen led blind detail by +0.89/5 (19 wins, one tie, eight losses). Its density advantage is real in that matched survivor sample, not a universal quality claim. Qwen also had 14 geometry refusals, three parse failures and three transport-uncertain outcomes.
- [ACAC-006 prompt follow-up](ACAC-006-original-blind-outcomes.md): Terra's short mechanical cue gained +0.30 detail in five complete triples (three wins, one tie, one loss), with small favorable composition/coherence changes. Keep the cue provisional. Terra at its tested 8192 cap supplied 17/18 verified; the Qwen 3072 cap cut off 8/12 and is not a fair quality comparison. The higher-cap hosted geometry pilot still had only 3/12 verified, including held unsent rows, and no complete visual pair. Direct hosted Qwen is currently held, not assumed recovered.
- [Tone and transfer](ACAC-005-followup-blind-review.md): harsh wording was not a reliable detail improvement over neutral in 45 complete native-text pairs. Shared-exemplar pilot had only one complete visual pair across explored routes; no established cross-model benefit. Live Terra multistep probes stopped before any valid checkpoint from immutable-material overlaps or truncated JSON. Do not simply ask for more turns.

## Main hypothesis
A tuned edit from a known-good checkpoint will add *readable structural detail* more reliably than a generic retry. A hosted Qwen editor might add a higher-quality tail, but only if it can obey the exact composition and drawing envelope. “Tuning” means adjusting one artist-facing knob between verified checkpoints, not changing model weights, physics, provider limits, or the grading rules.

## Stage A: earn the right to iterate
1. Freeze the working native schema, brief, material, seed/replicate and resolution. 256×256 is the cheap square gate; 512×1024 portrait tests full-body hierarchy. Initial brief is the original cyberpunk robot demon with the provisional mechanical cue. Keep comparisons separate by size.
2. Terra is the base author. Pin viable parent canvases using a predeclared non-aesthetic sample rule (e.g. stable hash per block, with the full raw base yield reported). Record its immutable parent hash, part/region bounds and forbidden pixels. Define named layers (silhouette/frame, construction, fine accents), preserving versioned operation arrays.
3. Each revision edits one small declared region, with a patch operations budget; require strict machine-readable command output. Rebuild the scene in scratch after each proposed edit from pinned source plus the revision, rather than painting repeatedly over protected pixels. Verify full stroke footprint, material permission, strict JSON, exact native hash and unchanged pixels outside the allowed region. No silent clipping, repaint, or auto-fixing geometry. Preserve the old checkpoint on rejection. One reason-coded repair per arm, maximum two art revisions. Do not judge parser failures.
4. Qwen joins only after the official, already-configured complimentary route independently demonstrates reliable exact inference again, with the right request/response shape and no outstanding ambiguity. First freeze a small known-valid guard canary and a predeclared few genuine held-out edits. If the route remains held, run Terra-only comparisons when authorized, preserving Qwen as explicitly unrun rather than replacing it.

## Stage B: compare interventions, not a pile of winners
Start with six same-parent blocks per resolution (12 blocks; 36 arms; up to 72 editor revisions before the optional one-per-arm repair). With 12 fresh base drafts and at most 36 repairs, that is at most **120 authoring calls** before judging and canaries (84 if held Qwen remains unrun). Counterbalance arm order, fresh state between arms, same regions, operation envelope, model-specific cap and revision count. Presentation state is common text-based native readback until actual image delivery is verified independently. Split formative review (used to revise) from blind final judges (never given branch, provider, costs or stage).

| Arm | Author/editor | What changes |
|---|---|---|
| A: repeat control | Terra → Terra | Same parent; neutral scripted instruction using a matched structured sham note, no adaptive hint |
| B: closed-loop tuning | Terra → Terra | Same parent; the tuner chooses just one allowlisted change from checkpoint evidence |
| C: Qwen challenge | Terra → hosted Qwen | Same parent, same exact treatment note format, validation and operator budget as B; swap only the editor route |

For B and C use the same frozen tuning note at the first revision. At the second revision use the same blind formative policy on each arm's actual checkpoint, and separately report first-edit direct comparison from later path-dependent results. Match caps within route where supported; report real limits and realized tokens. Keep two comparisons separate: A↔B estimates adaptive instruction versus generic retry, B↔C compares editor routes under that policy. Add Qwen neutral only as a later preregistered full factorial extension. One-shot baseline remains a reference, not the equal-budget control.

Candidate knobs: eye/face dominance, layering motifs in selected joints/seams/vents, stroke thickness, density by region, repeated motifs versus controlled blank space, or accent shapes. A tuner must cite one visible witness (“shoulder reads as a solid block”), propose one bounded change, and name what it will preserve. It cannot change model routing, access permissions, hard caps, canvas size or grading. Negative control: matched bland note with no aesthetic steering; mechanical wording, materials and palette stay fixed in the first phase. Any palette expansion is a separately checked phase given current material-overwrite limitations.

## Stage C: scale into Let It Rip only when it yields art
- Use 10–15% of measured, truly available complimentary budget for initial qualification; no assumption that observed tokens are official quota. Maintain separate Terra capacity and NVIDIA request/rate state. Increase batches on the validated route(s), not concurrency into a held endpoint. Retain capacity for final and holdout reviews. For example, expand to 32–64 blocks only after at least eight paired native blocks and no clear decrease in useful yield beyond the predeclared margin (proposed: ≤10 percentage points); predeclare replication sizes and margins before sending. Do not pool dissimilar shapes for quality conclusions.
- Fan out independent parents first, then taper to targeted revisions for strong cases with distinct opportunities. Preserve neutral wording and a simultaneous control stream. Use frozen held-out briefs and seeds (e.g. two original cyberpunk subjects with intentionally different visual hierarchy) for transfer, without selecting them afterward. If tuning improves a few survivors but creates more invalid drawings, report the trade-off. No automatic provider failover, no ambiguous resends, no paid route.
- Primary metrics: native-valid and useful yield per assigned arm, blinded paired detail, and both composition/coherence deltas. Also measure time to first verified checkpoint, time to usable winner, accepted edit fraction and tokens per usable final. Preserve the full six-axis rubric and prompt-fit floor. Missing art is not zero visual quality. Use two independent blind reviewers and a third on ≥2-point axis differences. Benchmark wall time and accounting are secondary to obtaining good verified art.

## Outside-CyberSand handoff graph
See [design-only JSON sketch](ACAC-007-handoff-graph.json). Start with editable JSON and a read-only node drawing rather than building a drag editor or changing the game. Each typed node receives artifact IDs/hashes and emits a receipt; the runner owns transitions and all budgets. No raw agent transcript becomes executable configuration. A repair is a new, explicit, bounded request with a stable identity, not an automatic retry of an ambiguous send. An append-only journal lets a fresh worker resume the last sealed checkpoint without duplication.

```text
Brief + pinned fixture → Terra draft → Validate → Scratch native replay
                                      ↑              │
                          One repair ─┘              ▼
                                              Formative review
                                                     │
                                                     ▼
                                         Tune one declared knob
                                                     │
                                      Terra / eligible hosted Qwen
                                                     │
                                 Validate + replay next checkpoint
                                                     │
                       ≤2 revisions, or stop ────────┴→ Blind score → Archive
```

An uncertain provider request goes straight to Hold; an invalid edit retains the previous verified version. Permanent output goes to ACAC/IO only after receipt review, with sanitized native pixels, grades, and provenance rather than model conversations or credentials.
