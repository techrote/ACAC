# Earth construction: appearance is not seepage

Five matched 512×512 Workbench pockets compare Packed Earth (56), Rammed Earth (109), and Adobe Brick (102) with a closed Plain Wall (1) shelf and the same Plain Wall shelf with a 12-cell slit. Each starts with 972 occupied Water cells above the shelf. Wave Flow uses its FreeMass carrier. The lower collector starts empty.

| Shelf | Collector occupied Water at ticks 0 / 8 / 32 / 96 |
|---|---|
| Packed Earth | 0 / 0 / 0 / 0 |
| Rammed Earth | 0 / 0 / 0 / 0 |
| Adobe Brick | 0 / 0 / 0 / 0 |
| Closed Wall | 0 / 0 / 0 / 0 |
| Open Slit | 0 / 156 / 277 / 559 |

The three drawn earth shelf masks remained at 840 cells each. Packed Earth has a green grass rim, Rammed Earth is banded and rusty brown, Adobe reads as scored golden brick. Pick based on appearance for this short shallow-water fixture, and author a real opening when the collector must fill. This measures occupied cells, not water mass, permeability in other conditions, long-term erosion, or dynamic support. Wall was a previously verified control, not a new entry.

Run python make.py OUTPUT_DIRECTORY into an existing empty directory. Use Suite.gd as the entry point of the isolated Workbench 047a8d743f8f adapter; set LIVING_ATLAS_ROOT to that folder. Use a blank LIVING_ATLAS_FRAMES for the headless arm and an existing Render subfolder for the Compatibility arm; use separate fresh profiles. verify.py compares the unmodified start and restored whole material planes, all sampled native crops, and the 20 valid framebuffer captures. Receipt and regeneration source are preserved; raw materials, saves and images are not published.
