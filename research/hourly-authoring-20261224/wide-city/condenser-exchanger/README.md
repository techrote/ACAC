# Exchanger Bridge

The upper bridge now has three visually different working zones: drive gear at
the west end, a finned exchanger with a charged header in the middle, and
glazed service instruments in the east. Copper plumbing crosses the deck into
a suspended receiver, leaving the lift shafts and the lower hall open. The
header, pipe walls and receiver are ordinary editable foreground cells, not a
flat backdrop. The water drains under native World Bench physics; this is a
gravity feed, not a simulated recirculating pump.

Apply `exchanger.json` immediately after the pinned neighbouring
`../condenser-district/district.json` recipe. The harness checks the exact
parent bytes, and the new overlay does not change the six published actor
placements, accepted map, or engine. The optional `make.py` rebuilds the
rectangle recipe when placed alongside that parent file.

For the focused witness, use the same isolated desktop Workbench launcher as
Condenser District, point `WIDE_DISTRICT` to the parent and `WIDE_EXCHANGER`
to this recipe, then run the supplied `roundtrip.gd`. It samples the water
at rest and after the flight and takes three normal-zoom native frames in
Compatibility mode. The Drifter flies an approach from the existing east
Condenser room, through the lower hall, up one existing lift and across the
changed upper aisle, then returns to the eastern room via the other lift.
This proves clearance around the new hardware rather than claiming a new
connection or a human playtest. See `evidence.json` for the measured
counts, exact recipe hash and receipt. "Outside" is the part of the sample
rectangle outside the designated header, pipe and receiver; these are
occupied water cells, not a pressure or mass measurement.
