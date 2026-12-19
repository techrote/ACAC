# ACAC-006 original batches: blind outcomes

66 assigned roles and 25 verified drawings, using the original caps only. Shared catalogue [source release 2c01fb5](https://github.com/techrote/techrote.github.io/commit/2c01fb50659837af39aeb3cfd4c7fa6312182a50) adds 66 entries and 25 visual grades while preserving earlier results. Each 8-bit grayscale PNG was reconstructed to raw L8 and matched its native SHA-256 and exact occupied-cell count before anonymous scoring. Two independent six-axis ballots covered all 25; none differed by two or more points on any axis. No mappings or raw transcripts were published.

| Route/arm | Assigned | Verified | Length truncations | Other blocking outcomes |
|---|---:|---:|---:|---|
| Terra prompt, cap 8192 | 18 | 17 | 0 | 1 parse |
| NVIDIA hosted Qwen, cap 3072 | 12 | 2 | 8 | 1 geometry, 1 scope |
| Local REAP, cap 3072 | 12 | 2 | 9 | 1 geometry |
| Local MACaQ, cap 3072 | 12 | 1 | 9 | 1 geometry, 1 parse |
| NVIDIA geometry exemplars, cap 8192 | 12 | 3 | 0 | 3 geometry, 1 parse, 1 transport uncertain, 4 not run |

In the five complete Terra prompt triples, the detail and mechanical variants each beat the original on detail in three blocks, tied once, and lost once (mean +0.30 points on the five-point rubric). Both were accepted in all six assignments versus five of six original. Mechanical also nudged composition (+0.20), coherence (+0.30) and prompt fit (+0.20); detail had +0.10 composition, +0.20 coherence and −0.30 prompt fit. **Provisional prompt to carry forward: mechanical**, but small n, mixed sizes and exploratory dimensions; retest before calling the difference reliable.

The three Qwen routes have exactly one common verified slot (256², original, replicate 2); do not rank local compression against hosted on this. NVIDIA's geometry experiment has no complete visual pair. Preserve the 26 high-cap retry assignments separately (9 REAP, 9 MACaQ, 8 hosted Qwen held) and report rescue yield per original confirmed cutoff, not as a whole-cohort replacement or capability ranking. Higher cap is 12,288; effective local context 16,384; local retries serial, remote route held. No context-swap experiment is included here.
