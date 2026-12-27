# Eave Rescue: choose when to open the water shutter

Two editable 512×512 boards give Oak and Thatch the same four enclosed fire bays. Every bay starts with 2,600 Water cells above its own closed 18×3 metal shutter and the same burning oil starter below. No missing-water or small-outlet confound. Use the four bays to see how fast the same water setup responds when released at the start, after the flame takes hold, after the flame reaches downstream, or not at all.

**Operate it in Workbench.** Open the board paused. With Empty and the Filled Rectangle tool, erase exactly one shutter strip at y=223–225: left to right x=19–36, 141–158, 263–280 or 385–402. Step or play, pause to release the next strip, then watch where the water actually lands. The reference run opens the first three at ticks 0, 48 and 144 respectively and never opens the fourth. Every release removes only its 54 Metal cells with no Water-cell count change at the instant of the edit. Reload restores the shutters, stock, ignition and water to the exact authored start.

| Sample | Release at 0 | Release at 48 | Release at 144 | Leave closed |
| --- | ---: | ---: | ---: | ---: |
| Fire cells at tick 80 | 272 | 458 | 676 | 694 |
| Fire cells at tick 176 | 181 | 230 | 414 | 549 |
| Fire cells at tick 384 | 10 | 1 | 0 | 39 |

Both boards gave the same figures. Early release cut the early flame hardest, but opening late still helped: it put 70 Water cells into the original starter rectangle at tick 384 and left no sampled Fire. The final frame alone would misleadingly make late release look best. All 1,450 roof cells in every bay survived at every sampled tick; this is a response-timing comparison, not a measured roof-saving deadline or a general extinguishing guarantee. Counts are occupied cells, not mass.

`make.py` regenerates both starting planes; `suite.json` records exact coordinates, timings, and hashes. The native Workbench replay and verification check the material planes, actual edit receipts, and eight private GTX 1650 SUPER Compatibility captures. Neither roster verification count (106/197) nor the public gallery changed.
