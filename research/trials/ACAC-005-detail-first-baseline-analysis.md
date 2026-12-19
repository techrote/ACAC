# ACAC-005 baseline: detail first, without losing composition or coherence

**Snapshot:** December 19, 2026, after the complete blind gallery rating pass. This is an analysis of the original single-turn `draw cyberpunk robot demon` baseline, plus a separate look at the Terra large-canvas extension, not a judgment of work in progress.

## Decision

**Use Terra as the reliable first-pass author, and NVIDIA Qwen as the ambitious detailing challenger.** Qwen's successful drawings have more structure even at matched canvas sizes and replicate indices. Terra yields more usable drawings when every assigned attempt counts and is faster on the available successful-run telemetry. Neither is an unconditional winner.

For next studies, keep **256×256** as the cheap square control, add **512×1024** for a full-body hero composition, and keep **128×128** as a stress test of pixel economy. Don't make 1024-square or the giant canvases default just because they have more pixels.

## Snapshot and scoring

[Catalogue](https://github.com/techrote/techrote.github.io/blob/873fce5899853934cfe0278c45c37a1accac3fa7/acac/catalogue.json) · [Ratings](https://github.com/techrote/techrote.github.io/blob/873fce5899853934cfe0278c45c37a1accac3fa7/acac/assessment.json) · [Timing where available](https://github.com/techrote/techrote.github.io/blob/873fce5899853934cfe0278c45c37a1accac3fa7/acac/batch-generation.json) · [Review procedure](ACAC-005-gallery-review-pass-01.md) · [Attempt outcomes](ACAC-005-launch-record.md)

- Baseline: **432 assigned, 247 attempted, 201 completed model responses, 139 verified and blind-rated artworks**. Six oversized Terra assignments (five rated) are excluded from every baseline statistic.
- The owner's preference is **detail & intricacy first; composition and aesthetic coherence equal**. Keep raw rubric scores unchanged. For a transparent sensitivity lens, the report uses `(2×detail + composition + coherence)/4`; these weights are an analytic choice, not declared owner weights.
- Distinguish visual quality conditional on exact replay from the observed usable-output yield per assignment. In this report, "usable" requires focus score ≥3 **and** prompt fit ≥3. Non-renders count against observed yield, never as a zero aesthetic ballot. Unrun or blocked genuinely are not evidence of the model's artistic quality.
- "Matched" joins exact `pair_id` (same size and replicate slot), not a shared random seed. Both sides must have rendered; this removes size imbalance but cannot remove survivorship or compare provider, model and settings independently. Ordinal means are descriptive. Sets are small; this is not a model-wide ranking.
- The benchmark measures **monochrome occupancy geometry**, not color, material choice, lighting, or animation. Uniform white here really means all cells drawn in the single Hard Wall material, not a lost palette.

## Route results

| Route/model | Verified / assigned | Detail | Composition | Coherence | Focus | Usable / assigned | Median recorded wall time (rated assets with telemetry) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Terra Free | 46/48 | 2.34 | 3.33 | 3.25 | 2.81 | 21/48 | 18.0 s (46) |
| NVIDIA Qwen4-35B-A3B | 28/48 | 3.11 | 3.50 | 3.57 | 3.32 | 17/48 | 53.1 s (25) |
| NVIDIA Nemotron Super VL | 34/48 | 0.54 | 1.19 | 1.15 | 0.86 | 0/48 | 12.7 s (34) |
| NVIDIA Nemotron Lightning | 21/48 | 0.33 | 1.12 | 0.98 | 0.69 | 0/48 | 13.9 s (21) |
| OpenCode Nemotron Super VL | 10/48 | 1.05 | 2.40 | 2.55 | 1.76 | 0/48 | 75.4 s (8) |

DeepSeek Free, MiMo Free, SubQ Free and NVIDIA MiniMax produced **no verified art** here. Those routes were blocked, timed out, or could not produce a replayable response. Do not extrapolate from those missing images. OpenCode Nemotron’s observed yield includes 33 unrun slots after its hold; its 10-art sample is not directly interchangeable with NVIDIA’s 34-art sample.

### Quality vs yield

- **Matched Qwen vs Terra:** 28 jointly rendered blocks across all eight sizes. Qwen leads detail in 19, ties one, trails in eight; mean detail advantage **+0.89/5**. Removing any one size leaves the advantage between **+0.74 and +0.98**. Composition is much closer (**+0.16**), coherence **+0.36**. This is chiefly a detail difference. Qwen leads the matched composite with equal weighting, 2× and 3× detail (+0.47, +0.58, +0.64 respectively); it is not an artifact of the chosen weighting.
- **Yield depends on how demanding the filter is.** On the stated usable cut: Terra 21/48, Qwen 17/48. At composite ≥3.5 with prompt fit still ≥3, Terra 13/48, Qwen 12/48. At composite ≥4 (same prompt guard), Qwen 5/48 to Terra 3/48. Detail ≥3 with prompt fit ≥3 gives 18/48 each. The elite tail is small and not decisive, but Qwen earns its place as a challenger.
- **Fix Qwen's geometry before changing its aesthetic prompt.** Of 20 assignments without an image, 14 failed native geometry, three failed parsing and three ended in transport uncertainty. Terra lost only two, both parser refusals. This does not establish that a constrained drawing vocabulary would recover all 17; it identifies a specific next intervention.
- **Do not fix Nemotron by giving it more pixels alone.** NVIDIA Super replayed more than Qwen yet had 0/48 reach the usable cut. In nine jointly rendered Super blocks on the two endpoints, OpenCode scored higher on the weighted lens in all nine; this is a reason to test harness and route together under matched conditions, not proof that OpenCode's provider is intrinsically better. Published results cannot disentangle author strategy, recipe or endpoint differences. Higher context and native validity are insufficient substitutes for an expressive drawing.

## What canvas size bought us

| Canvas | Terra pass; detail on passes | Qwen pass; detail on passes | Combined usable / assigned |
| --- | ---: | ---: | ---: |
| 64×128 | 6/6; 2.17 | 4/6; 3.00 | 4/12 |
| 128×128 | 6/6; 2.67 | 4/6; 3.00 | 7/12 |
| 128×256 | 6/6; 2.33 | 3/6; 2.83 | 3/12 |
| 256×256 | 6/6; 2.58 | 5/6; 3.10 | 6/12 |
| 256×512 | 5/6; 1.60 | 3/6; 3.83 | 3/12 |
| 512×512 | 5/6; 2.40 | 3/6; 2.83 | 5/12 |
| 512×1024 | 6/6; 2.25 | 4/6; 2.88 | 5/12 |
| 1024×1024 | 6/6; 2.58 | 2/6; 3.75 | 5/12 |

Qwen's strong 256×512 (3.83 detail) and 1024-square (3.75) survivor means come from **three and two** artworks. 256-square has **11/12** exact replays across Terra/Qwen and six usable; 128-square has seven usable and two of Qwen's best designs. The portrait choice is about room for a body and framing, not a claim that the portrait format won. Because the portrait heights are paired by width against square, pooling them also changes pixel count. Keep size explicit rather than announcing a general aspect-ratio effect.

Terra's large extension was **5/6 exact**, with **3/6** usable and detail ranging **0.5 to 4.0**. [One large drawing](https://techrote.github.io/acac/media/demon-7f44b2af12dc97d0.png) spends pixels on a slit eye, split blade shoulders and ladder-like ribs. [Another at 4096×2048](https://techrote.github.io/acac/media/demon-198381c12ed14aac.png) spends most of the visual mass on a near-solid body and detached stars. That contrast is more informative than a mean from five images; bigger buys room, not articulation.

## Visual cues worth putting in the prompting handbook

- **Detail should explain construction.** [Qwen's 128-square](https://techrote.github.io/acac/media/demon-242464877916ca0b.png) puts limited pixels into a grille, inset chest and articulated claws. [Qwen's 256×512](https://techrote.github.io/acac/media/demon-61ca67e405e76692.png) uses rings at joints and repeated lines as structural braces; the large blank plinth illustrates a remaining opportunity.
- **Use detail density to establish hierarchy.** [Terra's 512×1024](https://techrote.github.io/acac/media/demon-94fa4387844d9e45.png) gives different jobs to the eyes, grin, chest core and framing traces. The tight rectangular frame also competes slightly with the limbs; "more circuitry" alone would worsen it.
- **Repeat a motif, not filler.** [Terra's 256-square](https://techrote.github.io/acac/media/demon-581fd45ba7b4cd9c.png) repeats the angular language from eyes to wings and torso, leaving negative cuts to clarify parts. This is the concrete connection between intricacy and aesthetic coherence.

## Next controlled runs (recommendation; not launched by this review)

1. **Prompt experiment:** on 256-square and 512×1024, use exact baseline plus one-clause interventions, identical one-turn budget, independently allocated replicate slots and blinded judges. Start with the control and two additives: `draw cyberpunk robot demon. Give its joints, armor seams, and vents distinct mechanical detail.` and `draw cyberpunk robot demon. Keep the face dominant; repeat one angular motif through the armor and circuitry.` Under 200 characters. Hold composition/coherence together as a prompt arm, but score them separately. Call out a real loss on either axis even if detail improves.
2. **Geometry intervention in a separate block:** same brief, one strict in-bounds command example and explicit canvas width/height. Treat a validation/correction turn as a separate condition to preserve the one-turn comparison. Score verified per assigned, detail of survivors, and predeclared usable yield; never manually crop or repair the failed artwork to turn it into a pass.
3. **Art direction vs rework:** after that qualification, compare Terra-only to Terra base + Qwen detail pass. Pin the same native parent, give each arm the same region and preview, blind originals/revisions, and retain refusals. Do not mix this experiment with the existing reviewer-tone or exemplar transfer cohorts. Add more matched seeds before promoting an apparent winner.
