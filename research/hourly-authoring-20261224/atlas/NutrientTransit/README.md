# Nutrient Vein: intact conduit versus one-cell break

This is a CyberSand material pocket, not a biological model. In four otherwise
matched 512×512 starts, draw a 33-cell vertical Nutrient Vein (166), a one-cell Nano
Feed (139) at its upper inlet where specified, and an Edge-Weaver (164) on a long
hard boundary below where specified. The broken line leaves row 45 empty. There
is no water or heat in the pocket. Load it in the ordinary paused Workbench,
then step to 0, 64, 192, 400, and 640.

| Input | Native render at t400 | Scar Tissue at t400 and t640 |
| --- | --- | ---: |
| Feed, intact conduit, tip | Bright packet at the bottom outlet | 93 |
| Feed, one-cell gap, tip | Bright packet right above the gap; lower section remains dark | 93 |
| No feed, intact conduit, tip | No bright packet | 96 |
| Feed, intact conduit, no tip | Bright packet at the outlet without a tip | 0 |

Inlet Nano Feed becomes one visible Nano Waste cell by t64 in all three fed
arms, including the interrupted one. That distinguishes loading at the inlet
from delivery: a consumed pellet alone is not evidence it reached the bottom.
The conduit footprint itself is unchanged. It is useful as a visible
resource-routing cue, **not** as a demonstrated growth restart. The two fed
tips ended in exactly the same spot and made no extra Scar Tissue after t400.
A separate authoring trial would need to isolate the exhausted recipient and
demonstrate that a packet actually restarts it.

Build the four planes with `python make.py OUTPUT`, then run `Suite.gd`
against the Workbench named in the summary with the standard isolated Atlas
environment. Run `python verify.py OUTPUT` against the paired receipts;
`verify-pixels.ps1 -Root OUTPUT` reads the two fixed render pixels from the
1440×900 Compatibility frames. Their colors are display evidence, not a
direct read of internal resource counters. The JSON summaries preserve
counts and hashes; the render frames and raw planes are not committed.
