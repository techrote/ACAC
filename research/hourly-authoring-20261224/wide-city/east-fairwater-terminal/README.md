# East Fairwater Terminal

A wet destination beyond the Freight Cutover, not another closed hallway.
The prior inspection bay walks directly into an overhead deck above a
contained Wave Flow basin. Upper inspection windows look out over the
water; the basin includes west and east berth ledges, hanging service
lights, a floor under the water, and an open east service drop to its
lower ledge. The dry deck is at the old y323 height. No new gate, boat
mechanic, actor model or renderer is introduced.

The authored delta is 50,352 changed Play cells inside x7137–7599,
y221–489, including exactly 29,104 starting Water cells in the lined
basin. The only retreat into the previous Freight geometry is removing
the obsolete far bumper above the old floor. The prior copper seal, its
usable floor, prior upper loop, six-actor roster, and rear artwork are
not replaced. The underlying 8192×512 Play source is strictly pinned.

## Use the fixture

- **Upper landing:** walk right from x7080 in the prior Freight inspection
  bay and continue to the upper lookout. Turn around before the open
  drop to return along the dry deck. The fixture tests the ordinary
  Acrobat crossing and return, not an Acrobat-to-boat transfer.
- **Lower basin:** with `FAIRWATER_BOAT=1`, the fixture stages the already
  shipped Motorboat at x7220/y392. Throttle east along the open basin;
  reverse for the west return. The Boat witness uses ordinary throttle,
  reverse, pitch trim and brace. It does not touch the berth geometry
  or teleport the craft during the run. The ship's default spawn stays
  unchanged outside this witness.

Regenerate the Freight parent from the neighboring
`east-service-freight-cutover` source, then run
`python make.py ARCHIVED_WIDE_PLAY_U16 freight-parent.json candidate.json`.
The generator verifies the original and Freight hashes, checks the old
bumper, and writes a new editable rectangle recipe without altering the
inputs. Run `roundtrip.gd` via the original archived Workbench with
`res://scripts/clasp_wide_city_v3.gd`. Set `CLASP_WIDE_DATA` to the original
fixture, `SUTURE_DECK_RECIPE` to the new candidate,
`SUTURE_STOCK_RECIPE` to the Freight parent, `SUTURE_DECK_VARIANT=1`,
and `CLASP_WIDE_PROOF` to a disposable output directory.
`SUTURE_MANUAL=1` gives native manual controls. The separate native still
uses `CLASP_RENDER=1`, `CLASP_WIDE_CANDIDATE=1`,
`FAIRWATER_BOAT=1`, and `FAIRWATER_STATIC=1`.

See `evidence.json` for two native scripted input receipts and the actual
GTX 1650 SUPER Compatibility frame digest. The neutral boat start is a
short comparison, not a claim of permanent mooring or general water
performance. No human play, boat docking, continuous cross-actor transfer,
or live map update is claimed. Raw scenes, captures and saves are local.
