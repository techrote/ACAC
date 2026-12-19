# ACAC-005 follow-up blind review

This release adds 100 native-verified artwork images and their separate visual grades, plus eight non-verified result records, to the [ACAC gallery](https://techrote.github.io/acac/batchview.html). GitHub Pages source commit: [49c76e4](https://github.com/techrote/techrote.github.io/commit/49c76e498586c069221ee630f7aace7819f625c9). The existing 144 reviewed artworks and their scores were preserved (244 total). No raw responses, identity map, reviewer votes or private metadata were published.

Two independent reviewers viewed 94 anonymized paired artworks and six separately shuffled singletons using the existing six-axis rubric. Three artworks had a two-point or greater gap on an axis and received an independent third review. Final per-axis scores are the median, including midpoint for two reviewers. Native bytes matched the inspected anonymous original; all are monochrome by design. Purposeful layered marks, strong framing, and readable motifs mattered, rather than simply the number of occupied pixels.

## Matched reviewer tone result

Only the 45 native-text Terra harsh/neutral pairs with two verified outcomes are in this comparison. The comparison is conditional on both having rendered; two other complete visual pairs from other protocols are reported separately, not pooled.

| Axis | Harsh wins | Ties | Neutral wins | Harsh minus neutral (1–5) |
|---|---:|---:|---:|---:|
| Detail and intricacy | 16 | 12 | 17 | +0.078 |
| Composition | 19 | 12 | 14 | +0.156 |
| Aesthetic coherence | 14 | 23 | 8 | +0.144 |
| Prompt fit | 12 | 25 | 8 | +0.133 |
| Silhouette | 16 | 19 | 10 | +0.078 |
| Originality | 16 | 12 | 17 | +0.033 |

**Decision:** keep neutral as the default revision wording. Harsh wording did not reliably improve the primary detail axis, and the small composition/coherence shifts are descriptive, not proof of a general tone effect. Do not infer an image-feedback effect from native-text prompts, a model comparison from unmatched trials, or switching gains from the incomplete shared-exemplar results. References: [transfer dispatch](ACAC-005-transfer-dispatch.md), [tone protocol](ACAC-005B-harsh-retry.md), and [baseline analysis](ACAC-005-detail-first-baseline-analysis.md).
