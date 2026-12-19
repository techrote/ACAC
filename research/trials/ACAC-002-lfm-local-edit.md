# ACAC-002 · Local LFM direct claw edit

**Disposition:** Complete pilot; neither model applied a valid edit. This sampled one constrained task, not general local-model drawing quality.

A frozen Workbench run replayed 39 operations from the Terra robot-demon base. LFM3-1.7B (Q4_K_M) and LFM2.5-8B-A1B (Q4_0) then each had five turns at a 640-token cap to draw a claw on the existing work. Each received Terra's authored JSON **and** a text map of the applied hand crop, not the rendered image. Original canvas, wrist, and region constraints remained protected. The visible run displayed the Workbench; inference was on CPU in that pilot. An independent no-apply audit re-parsed the same complete candidates via a more forgiving Workbench path.

| Model | Turns | Completed | Truncated | Footprint failures on re-audit | Applied |
|---|---:|---:|---:|---:|---:|
| LFM3-1.7B | 5 | 1 | 4 | 1/1 completed | 0 |
| LFM2.5-8B-A1B | 5 | 5 | 0 | 5/5 completed | 0 |

The original strict path refused the six complete replies at parse/scope validation. Relaxing the parser allowed geometry evaluation, but none cleared the footprint gate; an MoE repeat crossed the boundary at (36,167) on four turns. Do not attribute the entire result to malformed JSON, and do not silently clip those writes.

**Positive control:** changed 437 cells, all attached, with zero outside changes. The gate rejected no-op, detached, blob and out-of-region overstroke controls. A no-model control established that the goal fits the region and can be applied through the actual engine.

**Limits:** one subject/edit/base, low cap for a verbose output protocol, no isolated crop-only arm, and CPU/quant choices in this pilot. Five turns on one task are not five independent drawings. A valid operation may still look bad; no model result reached that point in this pilot. The [evidence ledger](../evidence/pilots-20261219.json) identifies the retained archive.
