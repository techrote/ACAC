# ACAC-007B: legal location hints greatly raise edit yield, with a small-edit tradeoff

The execution cohort is ACAC008 (avoids conflating it with the original ACAC-007 design). Twenty-four matched blocks, 48 assignments, six distinct previously verified Terra parents per shape with two deterministic disjoint edit zones per parent. Both arms shared the creative brief, exact native edit-region/scope verification, material and resource envelope. B received 4–6 optional legal starter boxes; A received the same brief without them. Guard rejects invalid strokes before clipping or rewriting. A native replay with zero changed pixels is a no-op, not an editing success.

| Size | Arm | Assigned | Native accepted | Nonzero & in-scope | Median changed pixels among real edits |
|---|---|---:|---:|---:|---:|
| 256² | A no hints | 12 | 11 | 2 | 15 |
| 256² | B legal hints | 12 | 11 | 11 | 16 |
| 512×1024 | A no hints | 12 | 9 | 3 | 128 |
| 512×1024 | B legal hints | 12 | 12 | 12 | 15 |

All 43 rendered cases kept outside pixels unchanged, but only **23/24 hinted vs 5/24 controls** made nonzero in-region edits. By matched block 18 were hinted-only successes, five had two actual edits, and one had none. Do not treat the two disjoint regions of each shared parent as independent parents. Two square and three portrait pairs had substantive edits on both sides under the predeclared nonzero rule, but in portrait the hinted edits were often only isolated small marks vs large changes when the control worked. The median is conditional on actual changes, so it is not an aesthetic comparison. No blinded quality result yet; retain native-valid, nonzero and visible/usable edit as separate metrics.

For the next experiment, recommend a safe editable region neighbourhood instead of just small starter boxes, briefly state that hints are starting points and define an optional local size/structural preference prospectively, then blind the whole picture and edit crop. Never auto-place a hint or relax the guard. Corresponding model receipt totals 14,454 input plus 31,136 output, local provider telemetry only. This cohort started before the one-hour sprint and should not be added to sprint counts except by qualifying unique dispatch for the exact window.
