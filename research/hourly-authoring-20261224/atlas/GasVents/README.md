# Top-vent behaviour: Fuel Gas and Flammable Vapour

Four matched 512×512 CyberSand Workbench starts use the same Metal (28) case and
a 336-cell charge, with a sealed cap versus a 16-cell opening in the cap. The
matched Flammable Vapour (133) starts are an especially useful negative: the cap
is open, but this material collects at the bottom rather than rising. No heat,
spark, reaction input, or applied Water was added.

| Pocket | Visible gas cells at ticks 0 / 16 / 48 / 112 / 192 | What to look for |
| --- | --- | --- |
| Fuel Gas (132), sealed | 336 / 336 / 336 / 336 / 336 | A layer collects at the roof, staying at y46–53 by tick 192. |
| Fuel Gas, top vent | 336 / 336 / 336 / 68 / 42 | A plume through the cap; 208 cells above y44 at tick 48, reaching y16. |
| Flammable Vapour, sealed | 336 / 336 / 336 / 336 / 336 | A layer collects at the floor, y84–90 by tick 192. |
| Flammable Vapour, top vent | 336 / 336 / 336 / 336 / 336 | Same material footprint as the sealed control at every sample. |

Use top vents to show the difference between these two **in-game** materials
rather than relying on the names to predict their motion. The region of
observation is x16–230 and y16–111. The above-cap tally is y<44; it includes the
upper part of the vent itself. The plume reaching y16 proves it cleared the roof
(whose upper edge is y42). The later loss from the crop does **not** establish
whole-world disappearance or decay. This fixture does not test a lower vent,
pressure, ignition, a newer material ruleset, or real-world gas behaviour.

## Reproduce

Generate the four unlettered starts with `python make.py <scratch>`. Use the
pinned Workbench `047a8d743f8f362712f8b4ebbdf8de6c606a5ba2` and run
`Suite.gd` with `LIVING_ATLAS_ROOT=<scratch>`, headless first, then isolated in
Godot Compatibility at 1440×900 with `LIVING_ATLAS_FRAMES=<scratch>/Render`.
Create the Render directory and direct the graphical log to
`Render/native-render.log`. Use fresh profiles, and run
`python verify.py <scratch>` to check headless/rendered crop parity, retained
Metal counts, full starting-plane and reset hashes, gas footprints, and all 20
capture digests. Actual DevRig GTX 1650 SUPER captures were visually checked.
This directory holds the recipe, verifier and sanitized receipt, not the images
or native saves.
