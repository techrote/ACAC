# Wick Fibre: a liquid-fed strip and a broken path

Four 512×512 CyberSand Workbench fixtures: one 4-cell-wide, 15-cell-high Wick Fibre (162) strip touches Oil (16); the gap arm removes three rows from the strip while leaving the same feed and a 16-cell lower foot; the other arms use the intact wick with no feed or with Water (3). Same metal tray, no heat. Do not confuse the tan dry strip with a visual-only board or the metal with the wick.

| Tick | 0 | 8 | 24 | 48 | 96 | 160 | 256 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Intact: visible Oil cells | 544 | 540 | 534 | 531 | 524 | 520 | 513 |
| Interrupted: visible Oil cells | 544 | 540 | 534 | 532 | 528 | 528 | 528 |

On the intact strip the upper region visibly darkens; with a gap, the lower foot darkens but the separate top stays tan. The gap plateaus at 16 fewer visible Oil cells, matching the lower foot’s pore capacity; the intact path takes up 31 by tick 256. No-feed and Water controls stay pale, and occupied Water remains 544 in the Water case. The Wick Fibre masks and metal remain intact and no other material appears. This is the game's uptake and directional transport, not a laboratory flow rate, mass measurement, heat or combustion test. A designer can break the transfer with an air gap without removing the lower intake.

Recipe: run `python make.py <isolated-output-folder>`, set `LIVING_ATLAS_ROOT` to that directory, and run `Suite.gd` with the pinned 047a8d743f8f Workbench once headless and once graphically under isolated profiles. For the latter set `LIVING_ATLAS_FRAMES` to its Render folder (1440×900 Compatibility). Run `python verify.py <isolated-output-folder>` to check 28 real frames, the paired material readbacks and whole-plane reset digests. The draft retains the recipe and sanitized verified receipts, not authored saves or image files.
