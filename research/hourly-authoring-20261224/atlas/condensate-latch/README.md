# Condensate Latch

One editable 512 × 512 Workbench plate shows a bottom outlet that can be
opened while its charge is still Steam, but cannot deliver liquid until
the game converts Steam into Water. Four identical upper hoods begin with
1,596 Steam cells and four identical lower trays begin with 504 Oil cells.
The first three have the same Fire starter. The pane is Acrylic Sheet
(96) except for the hot sealed Terracotta Tile (48) comparison.

**Operate it:** Keep the Workbench paused between edits. At tick 48, use
Empty and Filled Rectangle to remove the left Acrylic gate at x31–106,
y248–251. At tick 192, open the second Acrylic gate at x153–228 and the
same rows. Coordinates are inclusive. Leave the hot Terracotta and cold
Acrylic controls sealed. Each live edit removes exactly 304 cells, and
does not move any Water on the same paused tick. Reload the named start
to reset.

| Bay, left to right | Water below at ticks 160 / 192 / 224 / 256 | Fire at tick 224 / 256 | Oil at tick 256 |
| --- | ---: | ---: | ---: |
| Hot Acrylic, opened at 48 | 0 / 0 / 178 / 778 | 363 / 0 | 16 |
| Hot Acrylic, opened at 192 | 0 / 0 / 444 / 936 | 596 / 0 | 14 |
| Hot Terracotta, sealed | 0 / 0 / 0 / 0 | 1180 / 31 | 14 |
| Cold Acrylic, sealed | 0 / 0 / 0 / 0 | 0 / 0 | 504 |

Opening while the charge is still Steam does not create an instant bottom
discharge. By tick 192 the second bay contains 1,622 upper Water cells and
no lower Water while still sealed. Once opened and resumed, both bays
deliver lower Water and lose their remaining Fire sooner than the hot
sealed control. Neither saved the fuel: the original oil had largely
burned by tick 160. Visible Steam rises again in the two live receivers
as Water meets remaining hot cells.

The Acrylic did not act as an automatic fuse. In the separate native
headless development comparison, hot Acrylic behind either Water or
Steam held the entire pane through the measured period. In the shipped
fixture it remains intact until the operator cuts it; the hot Terracotta
and unlit Acrylic remain fully intact throughout. Use this detail as a
condensate timing choice or late suppression feature, not a self-opening
fire stop, early fuel-preservation system, real-world temperature test,
or claim that these solids never burn. All measurements are occupied
game cells, not pressure, temperature or flow mass.

Rebuild with `python make.py` in a writable copy. Run `Suite.gd` using
pinned Workbench 047a8d743f8f362712f8b4ebbdf8de6c606a5ba2 and
`LIVING_ATLAS_ROOT` pointing at that copy. Use an isolated profile for
each run; for the graphical Compatibility arm also set
`LIVING_ATLAS_FRAMES` to a writable `Render` subfolder. `python verify.py`
checks both native receipts, two exact edit receipts, the full reset, and
five frame digests. No raw canvas, private saves, or captures are tracked.
