# Edge Outline: one tip follows an existing surface

Four dry, matched 512 × 512 CyberSand Workbench pockets. The positive arms put one Edge-Weaver (164) at (64, 63), immediately above the upper-left cell of a 24 × 12 block. Plain Wall (1) and Glass (35) share the same footprint. FreeTip keeps the tip but removes the whole block; WallNoTip keeps the wall but omits the tip. No feedstock, other agent, actuator, liquid, or label is painted into the samples.

| Start | Scar Tissue t0 | t16 | t64 | t144 | t320 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wall + tip | 0 | 7 | 27 | 55 | 71 |
| Glass + tip | 0 | 7 | 27 | 55 | 71 |
| Tip alone | 0 | 0 | 0 | 0 | 0 |
| Wall alone | 0 | 0 | 0 | 0 | 0 |

In both positive arms the original 288 substrate cells remain, and a single tip leaves Scar Tissue (145) on all four faces. At t320 the top/right/bottom/left scar counts are 24/12/24/11, with the last live tip still occupying a boundary cell. The render shows a cyan outline rather than filled material or autonomous airborne growth. This is a recipe for a boundary accent on these two supports; it does not establish behavior on every surface, a load-bearing seal, or what happens with added feedstock.

Run `python make.py <isolated-output-folder>`. Set `LIVING_ATLAS_ROOT` to the generated folder and run `Suite.gd` in pinned Workbench 047a8d743f8f first headless, then graphically in a separate profile using Compatibility at 1440×900 and `LIVING_ATLAS_FRAMES` pointed at its Render folder. `python verify.py <isolated-output-folder>` checks the 20 native captures, matched material readbacks, negative controls and whole 512 × 512 material reset against the authored planes. Raw renders and saved starts are not included.
