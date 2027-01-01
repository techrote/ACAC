# Atlas #176 - Climbing Vine contact placement (headless only)

This is a fictional decorative CyberSand cell-material witness. Start one cell of Climbing Vine (176) at (256,329) in a 512x512 scene. Every arm has the same 128x4 Plain Wall floor, while the wall-positive arms put a 4x180 Plain Wall column immediately to either side of that seed. A same-size wall placed 28 cells left of the seed and a floor-only arm are negative controls. No mature vine, feeds, actor or tool. The only variation is static placement of ordinary game cells.

| Case | t0 | t32 | t128 | t256 | t512 | above seed at t512 |
|---|---:|---:|---:|---:|---:|---:|
| Adjacent left wall | 1 | 75 | 144 | 144 | 144 | 120 |
| Adjacent right wall | 1 | 75 | 132 | 132 | 132 | 123 |
| Distant wall | 1 | 1 | 1 | 1 | 1 | 0 |
| Floor only | 1 | 1 | 1 | 1 | 1 | 0 |

Both adjacent arms plateau by t128 in this bounded fixture. At t512, the left-wall specimen has 117 cells to the right of the seed and no cells to its left; the right-wall specimen has 104 cells to its left and none to its right. No vine cells reach y<280. The distant-wall and floor-only cells remain single seeds. Plain Wall count stays at 1,232 in the three wall-bearing fixtures and 512 in the floor-only control through all samples. Adjacent arms also show a small count of other existing material IDs (#14 and #7); they are recorded, not interpreted. This is a practical placement cue for decorative map authoring: place a small vine specimen against a vertical architectural edge. This does not establish a universal growth rule or demonstrate a tall climbing canopy. No real-world botany/material claim.

Actual evidence: native headless run with one worker, WaveFlow off, exact prior Deckwalker evaluator package cca90f792582099047a5809de7c142fdd81883b1 and embedded native source 4a45d2381a54532edbcf67304cd76afaf795ad81. Native DLL SHA256 4986bf6b1e39ce3829abd5a332409b93e9ead01b908b827555cda9bce8dc6496; Godot console SHA256 d8055fb8c7e7f5010d7439ec69be051554055dae55a265f8647bd7301c34161c. Headless exit 0; verifier checked 20 complete count/region/state-hash records and four authored plane hashes. Exact counts and sanitized receipts in verification.json. No graphical window, owner desktop use, render or baseline resets were performed. Roster stays 132/197 native_render_verified; #176 remains not_started until actual native render admission.

Reproduce headless on a disposable project with exact native DLL and extension-list registration, separate local application/temp profile, copy cases.json and Headless.gd into the project, run the native console --headless --path <project> --script res://Headless.gd, and save the output to headless.txt. Place the receipt in the run directory and run python verify.py <run-directory>. Generate 512x512 schema-2 baseline planes using python make.py <fixture-directory>. For later graphical qualification, Graphical.gd is prepared for the same four names/tick set using ordinary native Workbench baseline/load/step/capture/reset, never synthetic images. Use an isolated full evaluator under the authorized shared capture lease, compare all 20 graphical whole-world count rows to verification.json, inspect the recorded actual screenshots and exact baseline resets, then separately admit #176 only if satisfactory. Graphical.gd is not yet executed or qualified.

