# Counterflow: separate powder, liquid and smoke

One unlettered, actorless 512 x 512 Workbench reference pocket. Each bay has the same starting charge: 207 Sand cells, 140 occupied Water cells, and 190 Smoke cells. The middle chamber is between a rising exhaust path and a settling path, with finite loads only.

| Bay (left to right) | Roof / floor openings | Sand below / Smoke above / Water below at tick 48 |
| --- | --- | --- |
| Selective | Gas Vent 209 above and Powder Sieve 208 below | 207 / 190 / 0 |
| Sealed control | Same openings filled with Metal | 0 / 0 / 0 |
| Open-aperture control | Same openings filled with Empty | 207 / 190 / 174 |

At tick 24, the left bay has 94 Sand in the lower catch and 167 Smoke in the upper plenum. By tick 48 the whole observed charge has separated as expected, with no Water below the sieve at any sample through tick 160. The open bay passes the solids and smoke sooner but admits Water into the sand catch; the sealed control admits neither solids nor smoke. This is the combined material-selectivity reference, not a repetition of the separate GasVents open-cap buoyancy test. Water counts are occupied cells, not mass. No real chemistry, filtration efficiency, reverse head, seal strength, or other powders/gases are certified.

## Authoring application

Make the lower trough meet the sides of the solid framework: a diagonal hole lets Water bypass the sieve and defeats the purpose. Place a separate overhead vent and catch, so the designer can see the gas direction without treating every opening as a free drain. Both interfaces are two cells deep here. Use finite loads and retain an accessible closed control. For a later application, feed the catch into a physical storage or process step only after it proves tolerant to retained liquid.

## Reproduction

Copy these scripts to a writable scratch directory before running. Run `python make.py`, then run the `Suite.gd` probe against the matching CyberSand project and native bridge. Set `LIVING_ATLAS_ROOT` to the scratch folder and leave `LIVING_ATLAS_FRAMES` unset for headless; enable OpenGL Compatibility at 1440 x 900 and set `LIVING_ATLAS_FRAMES` to the scratch Render directory for graphical sampling. Save the graphical log into `Render/native-render.log`; use a separate writable profile for each run. The probe creates a normal named Workbench start, confirms the complete material/finish bytes when saved and reloaded, reads exact native sample ticks 0, 8, 24, 48, 96 and 160, and restores the full starting material plane. Run `python verify.py` to validate both runs and four actual capture hashes. The fixture stands alone, without changing the original Hold21 roster or Atlas seed. Both membrane IDs are beyond the original 197-entry roster. No raw captures, saved maps or engine changes are included here.
