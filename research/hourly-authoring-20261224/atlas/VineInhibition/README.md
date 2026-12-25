# Branch Vine: one-cell inhibition boundary

Four matched 512x512 CyberSand Workbench starts each have four Branch Vine
(150) cells on a Plain Wall platform. Add no neighbor, a Plain Wall pixel
immediately right of each tip, an Inhibitor Cell (148) immediately right, or
an Inhibitor Cell two pixels right with one empty pixel between. The marks
are drawn in material cells, not labels; no water, heat, or intervention.

| Start | Tick 0 | Tick 8 | Tick 32 | Tick 96 |
| --- | ---: | ---: | ---: | ---: |
| Open | 4 | 19 | 129 | 388 |
| WallContact | 4 | 19 | 129 | 388 |
| InhibitorContact | 4 | 4 | 4 | 4 |
| InhibitorOffset | 4 | 19 | 129 | 388 |

In the actual Compatibility frames the open and offset arms spread into
four fan-like green vines. The contact arm remained four green pixels next
to four red-purple inhibitor pixels, from tick 0 to tick 96. The touching
ordinary wall was not sufficient to stop growth. The result distinguishes
direct inhibition from a one-empty-cell gap in this fixture; it does not
prove a universal range, a later recovery behavior, or effects on other
plants. Branch Vine is newly covered; Inhibitor Cell was already verified.

Build the starts with `python make.py OUTPUT`. Run `Suite.gd` with the
standard isolated Atlas Workbench environment, capturing ticks 0, 8, 32,
and 96. Run `python verify.py OUTPUT`. The summary records all sixteen
native frames as hashes and confirms exact whole-plane reset and matched
headless/native material crops. No raw planes or frames are committed.
