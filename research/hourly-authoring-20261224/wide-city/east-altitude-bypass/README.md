# Wide City — east altitude bypass
1 January 2027. A connected new traversal segment beyond the previously proven east split portal. Starting at that portal's actual lower exit, the first bridge-only attempt hit an existing machinery foot at x7502.79 and could not progress even after 1,501 native ticks. This exposed an actual connectivity obstacle, not a cosmetic problem.

The retained candidate cuts a 12-cell-high clear passage through the final foot of the descending machine slope at x7502–7524 (153 actual Steel/material-71 cells removed), adds a 38-cell steel cap along the top edge, and preserves the y323 ground. Farther east, a raised service bypass spans the basin: x7600–7772, y324–328, 865 Empty→Steel cells, ending exactly on existing east service floor at x7773. The intentional west gap allows ordinary walking down the old lower service ramp or jumping onto the upper bridge. No hidden teleport, trigger, actor change, engine patch, or simulated structural capacity claim. 36 added near-rear decorative support rectangles with two upright sets and 4 effect indicators mount the bridge visually; they are not collision bodies. The prior 139 rear rectangles remain byte-for-byte as ordered list prefixes, as do all six actors, setup 870 edits, and all Play bytes outside the exact 1,056 changed cells.

Parent Play da763d5dc0b7a79a7eccde3e3e505cb7b02886eedf68ebc1c308e55698b38c3a (east-split-portal). Candidate f6e2ea6a21b74ea5afbbd880271a2eae7902127bfd63472d047784b370c5fedc. Aperture-only control 44fe2a2225d891c139be1f1685fecfcef2fab823ec4fce9a8d78a319c7dc450d. The predecessor source checkpoint is not yet admitted remotely; reconstruct this dependent increment only after that exact recipe is recovered.

## Actual native movement
Pinned Matterworks Godot 4.7 / Rapier2D 0.35.2 package (seven exact source/runtime hashes in evidence.json). Saved original authored start before every local witness-only spawn at (7040,310), with save and reopen validation of exact Play identity, actors, edits and rear rectangles. Normal Workbench actor action gateway, gravity, collision and grounded-state observations only.

| Arm | Native result |
|---|---|
| Candidate upper | shoulder t350 x7548.92; upper bridge landing t391 x7605.09; arrived existing east service floor t529 x7811.28; return launch t664 x7619.39; returned west t711 x7547.25. All five markers, exit 0. |
| Aperture-only control | identical approach, same first jump; misses the upper landing and falls to x7621.87 y333.42 t400; exit 3. |
| Candidate lower | no jump; west shoulder t350, lower ramp t425 x7646.08 y346.10, returned west t1276 x7546.89 y319.49; exit 0. Slow uphill ordinary walking demonstrates a real alternate movement choice. |
| Initial bridge-only | blocked by prior existing machine foot at x7502.79 y318.57, phase 0/t1501; rejected rather than claiming a bridge alone opened a connection. |

The upper route reaches farther east and returns sooner than the no-jump ramp witness, but the endpoints differ, so this is not an equal-distance speed benchmark. No claim of whole-city completion, direct human play or other vehicle compatibility.

## Reproduction
Use make.py PREDECESSOR_PRIVATE_FIXTURE_DIRECTORY, containing exact candidate.play, candidate-setup.json and frame-recipe.json. It validates all parent hashes and original metadata and writes isolated candidate, stock and aperture-only starts. Never publish those raw planes or saved maps. run.ps1 candidate upper, portal upper, candidate lower each invokes the previously pinned runtime headlessly with isolated app data and normal controller actions; candidate exits 0 and aperture-only exits 3. verify.py FIXTURE INITIAL_FAILED_FIXTURE RUNTIME validates exact entire-Play changes, complete original setup and rear-prefix preservation, native observations, unchanged approach and runtime hashes. Optional -Render capture uses the existing shared bounded GPU lease; no foreground takeover. Publish only these narrow generators, witness code and compact numerical/source receipts, not raw private screenshots or logs.

The actual next substantive route should connect the east service floor into the remaining district beyond x7811, not rerun this bypass. The lower ramp uphill was slow and stepped; a later distinct mobility/visual design pass may improve it without erasing the upper/lower route decision.

Actual DevRig 1440×900 GTX1650 SUPER Compatibility viewport at 273% (camera origin 7510,270): the west jump gap, long horizontal steel catwalk and lower descending service slope are simultaneously visible; two rear-mounted forked supports visually anchor the bridge to the lower deck without collision, and overhead machinery clearances remain legible. The image shows the bridge, not the cropped western cut at x7502. Private image SHA resides in evidence.json; no raw screenshot is included.
