# Steel gate: finish changes appearance, not this acid reaction

CyberSand Workbench 047a8d743f8f, six matched 512×512 pockets. The collector
is separated by a 24×6 metal coupon in the authored platform. Run each
coupon with and without the same 800-cell Acid charge. Plain Wall is the
matched negative gate. The canvas itself is unlettered.

| Fixture | Target present at ticks 0 / 8 / 32 / 96 | Acid cells below first gate |
| --- | --- | --- |
| Steel Plate 62, wet | 144 / 110 / 16 / 7 | 0 / 0 / 61 / 520 |
| Rusted Steel 65, wet | 144 / 110 / 16 / 7 | 0 / 0 / 61 / 520 |
| Either steel, dry | 144 / 144 / 144 / 144 | 0 / 0 / 0 / 0 |
| Plain Wall 1, wet or dry | 1464 / 1464 / 1464 / 1464, includes fixture shell | 0 / 0 / 0 / 0 |

At each sampled tick the two wet steel masks also match, not just their
counts. A gray plate and rust-orange plate are interchangeable for this
particular break-through gate. The dry runs and the wall gate show that
loss and drainage are not spontaneous. This is a cell-material witness,
not a rigid-body, long-run, all-fluids, or real-world corrosion claim.

Generate privately with make.py, run Suite.gd through the pinned Workbench
in separate headless and Compatibility profiles, then verify.py. Exact
full material reset on reload; matching native headless and rendered
crop readbacks. All 24 GTX 1650 Super frames verified. The actual initial
finish contrast, drained metal gate and intact wall were visually checked.
No raw planes, frames or saved profiles are included.
