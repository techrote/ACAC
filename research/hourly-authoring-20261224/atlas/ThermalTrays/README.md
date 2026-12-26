# Thermal trays: a wax fuse and a stationary heat-shield tile

Six matched 512×512 CyberSand Workbench fixtures. Each has the same open metal catch tray and a 26×12 plate. The hot arm has a 26×7 sheet of Lava in direct contact with the top face; the cold arm has no Lava. Wax Block (125), Heat Shield Tile (131), and an existing Ice (9) reference are tested separately. No physical chemistry, temperature threshold, mass balance, or protection of a second component was measured.

| Material and condition | t0 | t8 | t24 | t64 |
| --- | ---: | ---: | ---: | ---: |
| Hot Wax: remaining Wax | 312 | 257 | 134 | 0 |
| Hot Wax: visible Oil | 0 | 55 | 178 | 312 |
| Hot Tile: remaining heat-shield cells | 312 | 312 | 312 | 312 |
| Hot Ice: remaining Ice | 312 | 207 | 72 | 81 |
| Hot Ice: visible Stone | 0 | 100 | 181 | 182 |

Every cold plate stays in its original footprint. The hot tile also keeps exactly its original footprint and the Lava stays above it. The hot wax instead loses the plate and leaves visible Oil in the tray; Fire and Smoke appear in the rendered pocket. Ice has a different response: the hot interface turns to Stone while Water and Steam appear. The late Ice count is not monotonic and is not a melt-rate measurement.

For authoring, wax can act as a one-shot heated release **when the resulting Oil and fire are welcome**. It is not a clean, inert disappearing barrier. Use the Heat Shield Tile where a visibly intact dark-lined tray matters in this fixture; this test does not establish an insulating advantage over other solids.

Recipe: run `python make.py <isolated-output-folder>`, set `LIVING_ATLAS_ROOT` to that directory, and run `Suite.gd` in the pinned 047a8d743f8f Workbench, first headless and then graphically with a separate isolated profile. For the second run set `LIVING_ATLAS_FRAMES` to the Render folder (1440×900 Compatibility). `python verify.py <isolated-output-folder>` checks 24 captured frames, complete material-plane resets, and paired graphical/headless material readbacks. Only source and sanitized receipts are retained in the draft.
