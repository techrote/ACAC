# Nano Seed and Branchite: activation versus continued growth

Three patches per 512-square tray. Nano Seed 141 or Branchite 143 starts above Plain Wall, with touching Nano Feed 139, no feed, or feed retained behind a one-cell separator. A Feed Only tray is the background control. Counts below are occupied cells in the sampled crop, not mass or claims about the underlying rule outside these starts.

| Tray | Branchite at ticks 0 / 12 / 32 / 96 | Interpretation |
|---|---:|---|
| Seed + touching feed | 0 / 26 / 92 / 234 | All three pads visibly sprout. Seed goes from 27 to 15; 12 Nano Waste cells are present by tick 12. |
| Seed + separated feed | 0 / 0 / 0 / 0 | Same initial feed count, but the separator preserves all 27 seed cells in this layout. |
| Seed with no feed | 0 / 0 / 0 / 0 | Seed stays put. |
| Branchite + feed | 27 / 85 / 305 / 368 | Already-placed Branchite extends from its starts. |
| Branchite with no feed | 27 / 132 / 477 / 560 | Already-placed Branchite does not need feed in this tray. Left-side open space differs; this does not establish that feed suppresses growth. |
| Feed only | 0 / 0 / 0 / 0 | No Seed or Branchite. |

For a controllable visual trigger, use Nano Seed beside an isolated feed pocket; don't substitute Branchite if you need it to remain dormant. A player-operated feed release was not tested.

Reproduce with python make.py OUTPUT_DIRECTORY. Run Suite.gd in the archived Workbench 047a8d743f8f with LIVING_ATLAS_ROOT pointing to that directory and fresh isolated profiles for headless and graphical runs. Leave LIVING_ATLAS_FRAMES blank for headless, or set it to OUTPUT_DIRECTORY/Render with graphical Compatibility; place the render log there as native-render.log. Run python verify.py OUTPUT_DIRECTORY. The verifier requires matching native/visible material samples, full authored reset and 24 real frame hashes. No raster captures or saved maps are in this commit.
