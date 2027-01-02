# Wide City | Exchange Sump Bypass

A ground-first alternative to the high Stilling Loft flight line. From the Pneumatic Exchange west headframe, drive the Scout down the west grade, through the sunken sump, and climb into Pump Hall. The tank has to keep its footing and make a deliberate turn at the far landing to get back. It does not require a jump, flight, digging, or a hidden lift. Visible reinforced piers under the road give the lowered passage a different construction from the headframe.

- The actual road is foreground terrain from x1758 to x2228, with the low service floor at y399 and a nominal 35-cell approach envelope. The authored supports sit under the road.
- The shallow grade was determined by the ordinary Scout: the first roughly 1:2 climb stalled at x2064. The gentler grade and a graduated join into the old Pump Hall floor work without changing engine, suspension or grip. A separately staged Drifter for the old automation also blocked the right lip; the Scout witness now uses the existing Drifter placement.
- This is an opt-in Scout start, not a change to the parent city spawn or actor roster. The other five placements are the normal assembled parent placements. The prior standard entry remains available via the old launch wiring. The new recipe makes no solid addition above y358, leaving the preceding upper flight corridor alone; it does not assert a fresh full flight replay.

## Rebuild and try

Apply the ordered rectangles in `bypass.json` after the exact `pneumatic-exchange/exchange.json` named by the parent SHA. `make-bypass.py` regenerates the recipe with that parent file beside it. Preserve the same 8192×512 baseline Play and existing lower/gallery overlays. Set `WIDE_BYPASS` to the new recipe and `WIDE_GROUND=1` to stage the existing Scout at the west headframe when using this `roundtrip.gd`. With `SUTURE_MANUAL=1`, drive with the normal left/right controls. Omitting `WIDE_GROUND` keeps the preceding manual actor placements. Omitting `WIDE_BYPASS` rolls back the new geometry entirely.

The focused witness follows the existing input entry point through Workbench Pilot to the native Scout. It starts on the old west landing, enters Pump Hall, and returns to the west landing in the same run; screenshots are for private visual inspection only. See `evidence.json` for actual gates. The source patch is editable, not a flattened raw map.
