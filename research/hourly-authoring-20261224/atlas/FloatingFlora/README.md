# A mirrored tray for CyberSand's floating plants

Use three same-position cells of Floating Fern (179) or Water Lily (192) in
a shallow 152×5 pool. Match every placement, the wall tray, and the three
Nano Feed cells in the dry comparison; omit the plant cells for one wet
control. This is an unlettered fixture, not an authored mature silhouette.

| Fixture | Plant-material cells, ticks 0 / 48 / 128 / 256 | Above the original waterline (y < 78), tick 256 |
| --- | --- | --- |
| Floating Fern, dry | 3 / 0 / 0 / 0 | 0 |
| Floating Fern, wet | 3 / 233 / 274 / 274 | 271 |
| Water Lily, dry | 3 / 3 / 3 / 3 | 3 |
| Water Lily, wet | 3 / 229 / 252 / 252 | 244 |
| Wet tray without either plant | 0 / 0 / 0 / 0 | 0 |

In this fixture, wet starters make a surface cover by tick 48; dry starters
do not, but dry Lily keeps its three cells while dry Fern loses its three.
The wet Fern mask spans x37–184, y74–78 at tick 256; Lily spans x33–184,
y72–78. Do not infer a plant's maximum footprint from a bounded tray, a
nutrient requirement (feed is not varied), an exact dormancy mechanism,
or water consumption from occupied Water cells. This is exclusively
a comparison of fictional in-game materials.

Generate the private start planes with `python make.py OUTPUT_FOLDER`.
Run `Suite.gd` using CyberSand Workbench 047a8d743f8f and set
`LIVING_ATLAS_ROOT` to the folder. Leave `LIVING_ATLAS_FRAMES` unset for
headless; for a separate isolated OpenGL Compatibility run point it at
existing `OUTPUT_FOLDER/Render` and use 1440×900. Retain its log as
`Render/native-render.log`. Run `python verify.py OUTPUT_FOLDER`.

The summary records full material-plane identity after reopening each saved
start, exact headless/graphical crop samples, and hashes of the 20 actual
DevRig GTX 1650 SUPER frames. Raw frames, planes and profiles stay private.


Visually checked the wet and dry pairs and the unplanted pool. The fern
makes a light green shelf mat; the lily makes teal pads with pink accents.
