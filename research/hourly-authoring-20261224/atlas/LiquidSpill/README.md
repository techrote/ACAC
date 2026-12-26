# Open ledge spill: Mercury versus Water

A 460-cell specimen starts on an open-sided shelf instead of the enclosed aperture in LiquidChute. This checks whether the visible silver strand and local mound persist with no ceiling or chute squeezing the flow. The geometry is identical across Mercury (33), Water (3) and the stationary Wall (1) negative. Wave Flow is active for Water; the comparison is about the shipped game materials, not an equal-solver physical experiment.

| Material | Receiver cells t0 / 2 / 8 / 32 / 96 | Rightmost cell at t96 |
| --- | ---: | ---: |
| Mercury | 0 / 0 / 0 / 19 / 84 | 114 |
| Water | 0 / 0 / 15 / 46 / 192 | 175 |
| Wall | 0 / 0 / 0 / 0 / 0 | 88 |

Receiver here means x ≥ 81, y ≥ 85 in the pictured crop, not the entire bottom tray. At t96 the native render shows Mercury dripping in a tight silver strand into a local mound; Water occupies a much wider strip at the bottom. Wall does not move. Choose Mercury for a visible slow metallic drip and Water for early spread in this specific ledge. Occupied Water cells are not water mass. No chemistry or general drain-rate claim.

Fifteen actual 1440×900 GTX 1650 SUPER Compatibility frames match native headless samples at t0/2/8/32/96. All three 512² material planes return to the exact authored start after reload. Replay: generate the planes with make.py; run Suite.gd against pinned Workbench 047a8d743f8f using separate headless and Compatibility profiles; then verify.py. Only fixture source and sanitized fingerprints are tracked; no raw planes or captures. Already-verified material IDs, so the roster count is unchanged.
