# ACAC-007 wave 1: tune while generating art

Source design: [ACAC-007](ACAC-007-tune-while-generating.md). Twelve hash-selected native Terra parents, six per canvas size. Twenty-four A/B first edits on the established free Terra route, prompt and region matched within parent; A neutral note, B one tuned creative note. Measured 6,630 input and 20,538 output tokens (local observed telemetry, not provider quota).

- All 24 requests returned, no Terra transport hold.
- 13 edits passed strict native replay and region guard (9/12 squares, 4/12 portraits). All 13 had exact unchanged outside pixels. Eleven edits were refused before native replay. Four native results were no-ops; nine actually changed pixels (seven square, two portrait).
- Three complete two-edit pairs remained for blind visual judgment, all 256×256. No complete portrait comparison. Missing/no-op candidates are yield observations, not zero aesthetic scores.
- Hosted NVIDIA Qwen: one separately identified low-cap text-only readiness request timed out after ~45 seconds without an HTTP status. No art requests or geometry canary sent, and no ambiguous retry. All 12 planned C slots remain unrun.

Two independent blind raters read both whole images and nearest-neighbor crop, without branch labels. Scores below use midpoint of both ballots per image. Detail differences (tuned minus neutral): r01 -0.5, r04 +1.0, r05 0.0; mean +0.17/5, one win/one loss/one tie. Composition unchanged in all three. Coherence differences +1.0, +0.5, 0, mean +0.50/5. The largest clear local improvement was turning flat/broken face marks into a purposeful multi-slot vent; the extra adornment in r01 crowded the eyes. The cohort is too small and survivor-biased to establish a tuning benefit or justify expanding by the preregistered eight-pair gate.

Next: improve prevention of mechanically invalid edits (without silently clipping or repairing); predeclare a new batch of smaller legal edit regions and a check requiring a visible, nontrivial change. Preserve the original results, reject ambiguous transports, and don't substitute text-only recovery for actual Qwen geometry qualification.
