# Acid gate witness

At 512×512, each arm starts with a 144-cell gate; the wet arms add an identical 800-cell Acid reservoir. Copper (53) and Chemical Glass (71) breach on this build, whereas Wall prevents a spill. Metal is the positive control. The numeric counts describe the original gate rectangle, not all scattered material.

| Wet gate | Cells still in gate at 0 / 16 / 64 / 180 | Acid cells below at 64 / 180 |
|---|---|---|
| Copper | 144 / 78 / 7 / 7 | 446 / 617 |
| Chemical Glass | 144 / 78 / 7 / 7 | 446 / 617 |
| Metal control | 144 / 70 / 0 / 0 | 363 / 538 |
| Wall control | 144 / 144 / 144 / 144 | 0 / 0 |

All dry gates retained all 144 cells. Run `python make.py <output-dir>` with an existing empty output directory, set `LIVING_ATLAS_ROOT` to it, then run `Suite.gd` as a Godot script with the pinned CyberSand Workbench. Empty `LIVING_ATLAS_FRAMES` is headless; a clean output folder in that variable enables graphical captures. Use an isolated profile. No original atlas or capture bytes are in this commit.
