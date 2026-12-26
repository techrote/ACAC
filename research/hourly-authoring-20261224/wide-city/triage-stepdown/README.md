# Triage step-down: mounted conduit, not a terrain fix

At the west entry to Triage Foundry, the existing deck drops from y298 at x5312 to y319 at x5335. This candidate adds a copper conduit and three hangers onto the existing rear canopy, plus a warm strip near the lip. In the inspected native comparison it reads as mounted utility hardware, not a new floor, jump arrow, or warning sign. The edit is 489 rear cells; the foreground, actors and simulation are not changed by the recipe.

## Rebuild

`python stage.py NEW_OUTPUT_DIR ARCHIVED_INPUT_DIR`

Use the original archived Workbench fixture with the three input files named in the script. The script checks the original hashes before creating the output folder. It emits candidate rear-layer manifests and an edit receipt. The east rear tile passes through the original tool's serialization unchanged in meaning. Work on a throwaway copy; this does not edit the running map. On this recovery pass the generated manifests and edit receipt matched the three historical candidate files byte-for-byte. A modified room-band input was rejected before output was created. Neither maps nor screenshots are stored here.

## Saved DevRig evidence (24 December)

Godot 4.7 Compatibility, GTX 1650 SUPER, original 8192×512 Play bytes SHA-256 `9b2af2e11b021693c0608d18983bdecf73eeaf389b830bb108cb6dab8ee2727a`. In the approach comparison crop the decoration changed 4,522 pixels; the Play-only crop differed by zero. This does not establish whole-frame parity or that a player notices the cue.

| Fixture | Native scripted Acrobat result |
| --- | --- |
| Original parking, stock Play, held walk | One of six markers. Stops at the lip, maximum x5311.708. |
| Original parking, stock Play, 2-tick hop at x5306 | All six markers in 105 ticks, both stock and conduit. Exact pose and velocity across 65 shared samples; ground/input flags agree. |
| Original parking, temporary ramp, held walk | Still one marker, maximum x5311.708. |
| Drifter moved clear to (5590,300), held walk | All six without a hop: stock Play 106 ticks, temporary ramp 105. |

All traces are forward-only from an isolated Acrobat start (5294,282), scripted through the normal Workbench action gateway. The ramp was rejected: the relocated Drifter already lets the stock floor work on this line. The cue remains an uninstalled art candidate; no claim about human play, reverse traversal or other actors.
