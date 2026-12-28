# Cast Flow Gate

Use a cooled casting as a game-usable water gate rather than only checking that its beads change material. The editable 512 × 512 fixture contains four isolated, equal 66 × 16 Water headers, Copper release caps, identical dividing decks, and empty independent catch basins.

| Bay (left to right) | Casting strip at release | Water cells below deck, tick 768 / 896 / 960 |
| --- | --- | --- |
| Cured cast | 20 cast Glass plugs | 0 / 0 / 0 |
| Missing plugs | 10 alternating cast Glass plugs and 10 voids | 638 / 969 / 1075 |
| Prefabricated | 20 initially installed Glass plugs | 0 / 0 / 0 |
| Operable release | Initially 20 cast plugs; eight opened at tick 896 | 0 / 0 / 691 |

The positive control is deliberate, not a paint operation disguised as conversion: at tick 384 the first, second and fourth strips still held 20/10/20 Molten Glass cells in their defined sockets; by tick 720 those same sockets held Glass. The third strip was Glass from tick 0. Removable Copper pins support the 20 socket seats per bay during cooling. At tick 720 one exact paused Workbench edit opens a 16 × 2 top hatch and removes 20 temporary socket supports per bay (208 cells total), without changing the cast/raw controls or moving water until stepping. At tick 896 a second paused edit removes eight cured plugs at x430–444 (even x only), y251, in the fourth bay, with the neighbouring rail material left untouched. Native Water then enters the fourth basin as a result of the new opening, while both intact comparisons still hold.

Build the editable material plane and setup recipe with `python make.py`; run `Suite.gd` with the pinned Workbench native app and `LIVING_ATLAS_ROOT` pointing to that directory, using an isolated Godot data profile. For hidden Classic capture also set `LIVING_ATLAS_FRAMES` to a writable output directory. Use `python verify.py` to compare headless and Classic receipts, reset, and image hashes with the same layout. The optional live exercise is to take control after casting, open the header and pull the backing pins, then choose which formed plugs to remove to meter water into the receiver.

Only current visible Water-cell occupancy is measured: totals can change as the same water spreads and is represented by more or fewer occupied cells. No mass-throughput, structural strength, damage resilience, or physical manufacturing claim. This is a new use of already verified Water, Copper, Copper Pipe, Molten Glass and Glass, so the catalogue stays at 121/197.
