# ACAC visual review rubric v1

**Version:** `ACAC-VISUAL-1`  
**Scope:** native-verified CyberSand drawings, including first attempts, revisions and saved iterative checkpoints. This protocol starts qualitative review; it does not rank models from an arrival-order sample.

## Review axes (0–5)

| Axis | 1 · weak | 3 · solid | 5 · exceptional |
|---|---|---|---|
| Prompt fit | Only one requested idea reads | Demon and robot read; cyberpunk is present | All three motifs are legible and integrated, not just badges |
| Silhouette & readability | Pose/face are hard to locate | Subject reads at a glance; some edges compete | Unmistakable pose and major forms both at thumbnail and full size |
| Composition | Off balance or accidental crop; no clear anchor | Framing and visual weight are purposeful | Focal hierarchy, negative space and aspect ratio strengthen the idea |
| Detail & intricacy | Mostly blank or repeated filler | Several specific, purposeful layers of detail | Fine structure supports form and discovery without clutter |
| Aesthetic coherence | Values, texture or edges fight each other | Mostly unified visual treatment with a few inconsistencies | Shape, value, rhythm and pattern reinforce a distinctive visual style |
| Originality | Generic motifs with little transformation | At least one memorable departure | Multiple distinctive, mutually reinforcing choices make the design recognizable |

A **0** is an observed absence of that property in an otherwise eligible result. Use **2** and **4** between the anchors. **Unreviewed is not zero.** Give a short visible witness for strong or weak scores. Do not score operation count, duration, canvas occupancy, length, material count or size as aesthetic merit.

## Keep independent outcomes independent

1. **Engine/transport:** API disposition, exact replay, parser and scope status stay in the attempt record. A missing image, timeout or refused replay receives **no visual score**, not a zero. A native pass says only that the image replayed exactly.
2. **Visual review:** inspect the same crop at common thumbnail width and native pixels; keep aspect intact. Hide provider, model, token usage, attempt number and experimental condition. Score the observed image, not the claimed intent.
3. **Pair comparisons:** choose matched seed/shape/size or the same parent. Randomize order and blind original vs revision or feedback treatment. Leave a primary scorecard before seeing its sibling's outcomes or any identity key.
4. **Eligibility and audit:** select calibration/holdout examples by a pinned stratified rule, never to feature the best art. A single verified ballot may be published as **provisional** only. Require two independent valid ballots for **reviewed**. If any axis differs by 2 or more, send it to a third blinded reviewer and use per-axis median; until then keep it provisional and label the disagreement. Report who/what produced ballots in the private audit without exposing the review or identity key to judges.
5. **Summary:** unweighted mean of the six axis aggregates, rounded to one decimal. Keep the six axes visible. Aggregate as a model comparison only with adequate matching across sizes/conditions and stated denominators; publish at least the native success fraction and coverage alongside any qualitative summary.

## Gallery contract

The optional `acac/assessment.json` publishes accepted ballots' sanitized aggregate by stable catalogue ID. Missing records render as **Unreviewed**. Only `ACAC-VISUAL-1` and valid finite scores count; a **Provisional** label never becomes a final rank. The public gallery is not the blind judge's input, and its default artwork order is not a ranking.

## First calibration: ACAC-005 Terra reference

Before rating, four fixed cells were selected from the completed native-verified Terra reference cohort: 1024×1024, 64×128, 256×256, and 256×512. Within each cell, the eligible ID with the lowest SHA-256 of `ACAC-VISUAL-1-calibration-2026-12-19-v1|<catalogue ID>` was chosen. This deliberately covers unfamiliar canvas sizes and aspect ratios; it is not a representative estimate of Terra or a comparison with any other model.

Two independent model reviewers saw only the anonymous native PNGs and the original subject. Both graded all four. Across 24 paired dimension ratings, no disagreement reached the two-point adjudication threshold. The assessed examples and visual witnesses can be explored in [Batchview](https://techrote.github.io/acac/batchview.html). Remaining art stays explicitly unreviewed until scored; this pilot is for calibrating the rubric and demonstrating the UI.
