# Fairwater roof service berth

The lower receiver already opens onto Fairwater's outer flight shaft. The shaft is unchanged; its destination now has a supported raised deck, a compact service hood and stop bumper, and two visible deck-edge marks. There is still room to fly past the berth instead of stopping. An existing craft can descend onto the berth, stand on it with the stick released, then take off through the original shaft. No dismount, payload handling, or other actor is claimed.

Apply the bounded, additive u16 delta to the exact published Fairwater Flight Transfer plane with `apply-delta.py`. Keep both axes of the original room band, the six actors, and the original actor placements. The verifier's lower-receiver staging is test-only. No previous occupied cells, water, supports, circulation or authored equipment were changed.

### Scoped replay

Use the native Workbench host and normal actor-action gateway from the earlier Fairwater flight test. `berth-check.gd.txt` is the exact movement and landing witness function (not a standalone Godot project). In the replay profile only, stage stock Drifter #5 at (8173, 414) in the already-established lower receiver and leave all authored spawns alone. The accepted sequence is shaft ascent, westward approach, positive grounded collision on the berth, 48 neutral grounded ticks, lift-off, eastward return, and descent to the original lower receiver region. The last leg does not require or claim lower docking. See both sets of accepted witness marks in `evidence.json`.
