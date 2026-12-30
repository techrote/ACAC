# Screened Steel: feed a bloom from a coal hopper

One actorless 512 x 512 Workbench pocket: a Powder Sieve (208) meters native Coal (27) into a narrow hearth, where the moving coal settles onto a 68-cell Bloom Steel (268) billet. The billet seals the top of a contained, direct-contact Lava (8) jacket. Coal and heat must meet at the same billet cell to produce Steel Plate (62). This is an actual material conversion, not a sensor wired to a pre-existing output.

| Bay | Hopper / jacket | Coal below the sieve at t96 | Steel Plate at t96 and t160 |
| --- | --- | ---: | ---: |
| Left | Coal / live lava | 744 | 68 |
| Middle | Charge withheld / live lava | 0 | 0 |
| Right | Coal / same-shaped cold metal | 744 | 0 |

All bays start with 68 cells of Bloom Steel and no output. At tick 48 the charged bays already have 672/667 coal cells below their sieve but no output, avoiding the impression that crossing the screen alone converts the billet. The two controls' entire original billets remain through t160. In an earlier geometry with the lava resting at y293 and a gap to the billet at y289, the full coal charge arrived but no steel formed by t160; put the jacket directly against the billet for this design. The tested rule responds to contact with Coal and heat; it does not consume the observed Coal or establish an in-game fuel/economy balance. IDs 208 and 268 are outside the original 197-entry atlas ledger, which is unchanged.

## Reproduction and use

Run `python make.py` in a writable scratch copy. Run `Suite.gd` with the retained source-matched CyberSand 99a6e61c project and native bridge SHA-256 listed in `verification.json`; this is not a claim about a later main revision. Set `LIVING_ATLAS_ROOT` to scratch, keep `LIVING_ATLAS_SELECT` empty, leave `LIVING_ATLAS_FRAMES` empty for headless, and use separate writable profiles. For graphical verification set `LIVING_ATLAS_FRAMES` to the scratch Render directory, select Godot OpenGL Compatibility at 1440x900, and write `Render/native-render.log`. Run `python verify.py` after both runs. The probe writes and reloads the editable named Workbench start (material and finish bytes checked), captures processed native states, and resets to the full initial material hash. No preset update, gameplay route, engine change, or claim about the whole material roster is included.

Use the left section as a material-fed sheet-production reference. Keep the output visible against cold frame stock and return the live and withheld fixtures to their common start before trying a next pocket that breaks or moves the resulting sheet. It is formed in place, not automatically extracted.

