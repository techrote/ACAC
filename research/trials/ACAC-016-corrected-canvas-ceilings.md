# ACAC-016: corrected canvas ceilings

2026-12-19 · single-turn art · six subjects: robot, gremlin, goblin, gargoyle, raptor, dinosaur. Square and 1:2 portrait at 32, 64, 96, 128 and 192 pixels of height. Common scoped prompt, blank starting canvas, one Hard Wall material plus authorised erase, same native stroke guard. **32,000** maximum output on all small cases; separate 512-square Terra correction used **128,000**. No local Qwen and no paid fallback.

| Route and set | Replies | Native accepted | Median API wall time | Recorded input + output tokens |
|---|---:|---:|---:|---:|
| Astra Free, small | 59/59 | 56/59 | 25.417 s | 155,073 |
| Terra Free, small | 60/60 | 50/60 | 15.6545 s | 103,981 |
| Terra Free, corrected 512² | 12/12 | 12/12 | 16.726 s | 24,133 |

The 59 exact matched small cells give 46 both accepted, 10 Astra only, three Terra only, zero both refused. The unmatched 32×64 raptor succeeded on Terra and was deliberately excluded on Astra because its superseded low-cap request did not have a terminal receipt. The result measures format/geometry reliability and observed API wall time, not model ability or visual quality. Single sample per cell; no seed exposed on the hosted responses. Earlier low-cap cohorts stay separate. No API truncations at the corrected ceilings.

Astra refused three stroke-scope cases. Terra's ten small refusals were three stroke-scope, three geometry and four parse. Fixed-ceiling comparison shows that a complete provider reply is not a native success. Blind composition, detail and coherence ratings were not measured in this run. Do not rank the models aesthetically on acceptance alone.

Source evidence: existing standalone corrected cohort plan, per-call receipts, and each route’s complete single native replay manifest. Summaries read after terminal at 23:10 UTC. Counters are provider-reported usage for these requests, not official daily quota. No production Workbench setting or repository defaults changed.
