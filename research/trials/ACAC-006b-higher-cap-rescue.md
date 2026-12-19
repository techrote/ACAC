# ACAC-006B: higher-cap retry, 19 December 2026

This is a selective rescue of previously output-capped assignments, not a replacement for the matched 3,072-output-token cohort. This retry used 12,288 output tokens and 16,384 local context. The 18 local assignments are terminal; eight NVIDIA assignments stayed held and were **never submitted**. No new generations were triggered by review.

| Route | Assigned | Verified native | Other terminal result |
|---|---:|---:|---|
| REAP192 | 9 | 7 | 1 nonexact operation response, 1 scope refusal |
| MACaQ-R | 9 | 7 | 1 output cap, 1 geometry refusal |
| NVIDIA Qwen | 8 held | 0 | Not sent; exclude from attempted denominator |

For the seven verified renders per route: REAP used 24,285 output tokens and 2,887.37 cumulative request seconds (383.03 s median); MACaQ used 26,822 and 3,098.23 s (460.69 s median). Rejected or capped calls: REAP used 3 tokens/8.39 s and 2,840/343.45 s; MACaQ used 12,288/1,517.29 s and 7,129/879.56 s. These are receipt wall times, not GPU-only throughput, daily billing, or normalized speed comparisons.

Independently decoded and verified all 14 monochrome native PNG planes against their occupancy counts and recorded hashes. Two reviewers independently scored all 14 anonymized renders on the six [ACAC-VISUAL-1 axes](../../docs/VISUAL-REVIEW-RUBRIC.md). All per-axis disagreements were below two points, so the per-axis means required no third review. The canvas is a binary occupancy image, not a colour rendering. The [gallery](https://techrote.github.io/acac/batchview.html) provides a separate cap-rescue cohort.

Five exact condition pairs survived across both local checkpoints. Do not infer a model ranking, a pruning-only effect, or a hosted comparison from that selected survivor subset. Unsent and failed rows receive no visual score.
