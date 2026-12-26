# Dry substrate growth witness

Bramble Shrub (175), Carpet Moss (177) and Meadow Grass (173) each start from the same four inoculation cells. Each has a matched dry pair: a six-cell-thick bank of Packed Earth (56) or Plain Wall (1) on the same lined base. Geometry, camera, tick schedule, and starting plant-cell positions are identical. Plain Wall is the substrate control, **not** a no-growth control; Meadow Grass is the reference grower from TidePlants.

| Plant and substrate | t0 | t8 | t32 | t96 |
| --- | ---: | ---: | ---: | ---: |
| Bramble Shrub / Packed Earth | 4 | 222 | 869 | 1894 |
| Bramble Shrub / Plain Wall | 4 | 119 | 443 | 585 |
| Carpet Moss / Packed Earth | 4 | 228 | 534 | 552 |
| Carpet Moss / Plain Wall | 4 | 127 | 304 | 329 |
| Meadow Grass / Packed Earth | 4 | 219 | 983 | 1561 |
| Meadow Grass / Plain Wall | 4 | 93 | 269 | 326 |

These are occupied cells of the target plant in the sampled pocket, not biomass. At t96 the Packed Earth crops contain 489 Packed Earth cells, down from 648 in every planted case, but there is no unplanted earth arm: neither consumption nor a nutrient mechanism is established. No Water material was placed or found in sampled pockets. Neither plant requires Packed Earth to spread in this fixture. The final renders show a nearly continuous bramble canopy on Packed Earth versus broken tufts on Wall. Carpet Moss stays low in both, but runs almost the full bed on Earth and leaves more margin on Wall. For map dressing, use earth behind bramble when you want canopy build-up, not as an on/off trigger; test clearance before placing it beside a traversal seam. The paired outcomes also include any changes to the bank material itself during simulation.

## Reproduce

Run `python make.py <scratch>` to generate the six 512×512 starts. On the pinned CyberSand Workbench (`047a8d743f8f362712f8b4ebbdf8de6c606a5ba2`), run `Suite.gd` in headless mode with `LIVING_ATLAS_ROOT=<scratch>`, then again in isolated Godot Compatibility mode with `LIVING_ATLAS_FRAMES=<scratch>/Render` (create that directory and direct the engine log to `Render/native-render.log`). Run `python verify.py <scratch>`. It compares headless and graphical samples, verifies the saved starts and exact full-plane resets, and records frame sizes and hashes. The witness was run on a GTX 1650 SUPER; only the generator, runner, manifests and sanitized receipts are tracked. No raw planes, renders, or player saves are included.
