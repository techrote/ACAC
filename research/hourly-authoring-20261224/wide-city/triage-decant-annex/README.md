# Triage Decant Annex

A service band beyond the former Triage receiving landing. The full 8192 × 512
canvas now has a continuous supported deck past the previous breaks,
freestanding inspection frames and a physically separate lower wash receiver.
The roofs, supports, floors and valve are actual editable Play material.
The separate rear artwork, west routes and engine are untouched. The six
actor roster stays intact; the isolated replay uses the final approach of the previous Triage
Acrobat staging start, not a warp partway through the trip.

## Build and operate

1. Use the archived 8192 × 512 Play plane and the published Triage Intake
   `intake.json`. Run
   `python make.py ARCHIVED_WIDE_PLAY_U16 ../triage-intake/intake.json candidate.json`.
   The recipe verifies both the original and applied Triage parent hashes
   before writing a new ordered rectangle recipe. The added cells are
   scoped to x6078–6440, y240–449; it does not change the west-side Equalizer.
2. Run `roundtrip.gd` as the SceneTree script on the original archived
   Workbench with `res://scripts/clasp_wide_city_v3.gd`. Set
   `CLASP_WIDE_DATA` to the pinned fixture, `SUTURE_DECK_RECIPE` to the
   generated candidate, `SUTURE_STOCK_RECIPE` to the original Intake recipe,
   `SUTURE_DECK_VARIANT=1`, and `CLASP_WIDE_PROOF` to an isolated output
   folder. Use `CLASP_RENDER=1` and `CLASP_WIDE_CANDIDATE=1` for the capture
   arm. Use `SUTURE_MANUAL=1` for ordinary keyboard controls.
3. From the existing apron, walk east with ordinary Acrobat controls. Use a short jump if a contact catches on the return.
   The annex is east of x6030. The wet workroom is below the dry inspection
   deck, not a forced swim. To open its drain, pause and use Empty filled
   rectangle at x6218–6233 and y394–398, inclusive. Resume to watch the header
   empty into the lined receiver. No new switch behavior or tools are
   required. Reload the unedited start to restore the cap.

Scope: this is an isolated authoring recipe and Workbench run, not a live
map install or a claim about other actors, human play or arbitrary seeds.
`evidence.json` records normal action readbacks and fluid material occupancy
in the sampled chamber; occupancy does not measure volume or mass.

## Native evidence

The candidate adds 18,359 changed Play cells. The native scripted Acrobat
starts at the known last Triage approach (x5960). It reaches grounded
x6441.62 at tick 323 and returns grounded past x5960 at tick 904, with every
recorded mark crossed in both directions. Ordinary Space recovery taps were
needed on the westbound leg; steady held movement alone caught at about
x6314. This is not a claim that the deck can be crossed hands-off.

In the separate rendered run, the intact header read 560 Water cells,
the cap read 80 copper cells, and the receiver read zero Water. Removing
the cap at paused tick 0 left the upper reading unchanged immediately.
At tick 141, after resuming, the upper tank read 24 and the receiver 629
Water cells with zero sampled outside their chamber. Two real GTX 1650
SUPER Compatibility frames show the sealed and operated receiver.

Set `CLASP_DECK_ONLY=1` to run the two-way witness without a further paint
operation. For the separate rendered chamber witness, set `CLASP_STATIC=1`
with the render flags above. The runner does not require a replay of the
rest of Wide City.
