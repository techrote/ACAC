# Glass Recovery Wing: actual recovered glass, not a decorative foundry

This extends the exact Quartz Foundry Wing, a connected branch of the ongoing 8192 x 512 Wide City canvas. The existing Solution stock, duct, 48 Quartz starter cells, 468-cell Lava reservoir and first two equipment valves are retained. A third Water reservoir and a sloped refractory return channel occupy the unused right furnace bay. A fourth valve in the original bath floor pours down through an actual 16-cell chute into a new enclosed refractory mould below; the original continuous city floor remains under it. Nothing here authors Glass, MoltenGlass or new Quartz. This is a real staged, operable material process using normal equipment selection/toggle, not an autonomous circuit.

The preceding attempt allowed Water into the upper mixed bath while the floor remained closed. It made only five Glass while leaving most melt hot: the Lava develops Stone/crust at the interface. Moving the material down into a lower mould first makes the actual recovery observable and improves the cooling step. The melt remains mixed; this is not pure casting or an efficient glass factory yet.

## Operation and measured results

Start the editable named save at its reset state. Leave original west valve 1 shut. Run approx 896 simulation ticks (about 15 simulated seconds at 60 ticks/s). Select valve 2 and toggle the Lava feed. Run another 896 ticks, then select valve 4 to open the refractory outlet and wait 256 ticks. Finally select valve 3, which opens the Water feed. Continue approx 704 ticks to the last sample. Valve plate rectangles and exact timing in equipment-delta.json.

| Sample | Upper+lower hot Glass | Lower mould molten | Lower mould solid Glass | Lower mould Lava | Lower mould occupied Water | Regional Steam |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| t896 pre-heat | 0 | 0 | 0 | 0 | 0 | 0 |
| t1792 before mould outlet | 68 | 0 | 0 | 0 | 0 | 0 |
| t2048 before Water | 68 | 67 | 0 | 417 | 0 | 0 |
| t2112 | 64 | 64 | 4 | 422 | 8 | 42 |
| t2752 | 46 | 46 | 22 | 375 | 297 | 472 |

All occupied Solution+Quartz+MoltenGlass+Glass totals remain 3,472, and at least 20 of the 68 generated hot Glass cells must be from upstream precipitation beyond the seed charge; this is an inventory bound, not a tracked individual particle. Full material census in sampled region accounts for all melt, including the one not yet in mould at t2048. The Water and Steam numbers are occupancy only, not conserved liquid mass. No exterior Lava/Glass in the measured foundry region; 3,933 Chemical Glass cells, prior 44 gate cells, earlier 1712 stock/48 receiver, six actors and continuous 674-cell city floor retained. Reset/reopen restores identical authored region hashes.

Matched negative controls on identical authored Play: hold mould outlet closed but open Water, then no molten or solid reaches the mould (four solid Glass remain in the upper bath); hold Water closed but open mould outlet, then all 68 molten reach mould with zero solid Glass by t2752. Native headless and actual GTX1650 SUPER OpenGL Compatibility capture agree at every recorded stage, including the region hashes. Both controls use the exact same start, heat timing and stock. Actual captured mould clearly contains hot material; final frame shows cooled patches plus surrounding hot material. No claim of pure separation, complete solidification, actor traversal, geometry strength, new renderer or current-main/Vulkan qualification. No direct material painting in operation.

## Rebuild / evidence

Apply the bounded 4,050-cell Play delta against the exact Quartz Foundry Wing parent using apply-delta.py. No existing product or source stock changed; 526 previously occupied structural/decorative cells were edited inside the guard, plus 3,524 previously empty cells. Verify exact target SHA. Append both new valves using equipment-delta.json. The native-suite.gd is the actual Workbench driver for the existing pinned Wide City archive using staged normal valve operations, with SUTURE_NODRAIN or SUTURE_NOQUENCH environment variables for controls. The base is the same historical archive as the Quartz Foundry Wing, not current main. verify-receipts.py validates sanitized evidence.json. Editable named save and actual frame captures are delivered privately; raw planes, captures and private machine paths are not part of this source record.

Next: develop an actual separation/cooling geometry so the recovered melt can solidify independently of the remaining Lava, ideally a local reusable channel or compartment, not a substituted stock or scripted completion. 

