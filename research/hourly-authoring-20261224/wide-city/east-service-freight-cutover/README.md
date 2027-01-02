# East Service Freight Cutover

The pinned East Service archive has a real stop at the end of its lower
gantry: x6815–6817, y317–322. The earlier receiving throat around x6620 is
rear artwork; there is no pre-existing Play district east of the Crossover.
This recipe opens that specific old stop and adds a supported service
deck, a copper-sealed freight lintel, an inspection bay and a turnaround
behind it. The existing Crossover upper line and the reactor's rear art
are retained. New under-deck fixtures attach to the deck and carriers,
rather than floating in the void.

The authoring scope is x6815–7149, y217–392. The original lower deck remains
at y323, and the extension meets it at the same height. It uses ordinary
editable Play, not wayfinding-only art or a new game mechanism. The layout
recipe changes no actor settings; the isolated witness stages an existing
Acrobat at x6535/y314, inside the previously proved lower interface. The
full 8192×512 extent and six actors remain.

## Operate it

Walk east from the old Crossover lower bay. The orange copper seal stops
the Acrobat; the green lamps sit on the retained lintel, not on the
removable section. Pause, choose Empty with a Filled Rectangle, and remove
x6946–6950 and y279–322 inclusive. Keep the floor at y323 and upper lintel
y268–278. Resume, walk into the inspection bay and turn around. Restore the
unmodified candidate setup to replace the seal. This is a live Workbench
edit in a play fixture, not a new button operated by the actor.

## Rebuild

Use the pinned 8192×512 archived Wide City Play plane. Generate the upstream
Decant and Crossover recipes via their own `make.py` scripts, then run
`python make.py ARCHIVED_WIDE_PLAY_U16 crossover-parent.json candidate.json`.
The generator verifies both input material hashes, the old stop and
original end of the walking deck, builds the new fixed boundary, and writes
an editable ordered rectangle recipe. It does not write to its inputs.

Run `roundtrip.gd` as the archived Workbench SceneTree script with
`res://scripts/clasp_wide_city_v3.gd` present. Set `CLASP_WIDE_DATA` to the
original fixture, `SUTURE_DECK_RECIPE` to the candidate,
`SUTURE_STOCK_RECIPE` to the Crossover parent, `SUTURE_DECK_VARIANT=1`,
and `CLASP_WIDE_PROOF` to a fresh output directory. `SUTURE_MANUAL=1`
uses native keyboard controls. For the separate static native scene arms,
use `CLASP_RENDER=1`, `CLASP_WIDE_CANDIDATE=1` and `CUTOVER_STATIC=1`.
No raw maps, owner saves or capture images are included.

## Native evidence

On DevRig Godot 4.7 / Rapier2D 0.35.2, the staged Acrobat starts at x6535,
reaches the still-sealed freight pocket and stays supported against it for
24 sampled ticks without crossing. A confined live edit changes 220
Copper cells to Empty at the same paused tick; the 55 lintel and five
sampled floor cells remain. Normal held actions then reach the inspection
bay at x7106 and return west of x6535 with no jumps. See the exact
coordinates and phase times in the verified receipt, as well as the two
native Classic/GTX1650S frame hashes for the closed/open geometry. These
were scripted standard Workbench inputs, not a claim about human play,
different actors, or an update to the live map.
