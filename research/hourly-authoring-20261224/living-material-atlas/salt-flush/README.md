# Salt Flush � Freshwater versus brine

A four-bay editable Workbench reference: an elevated charge falls down a service chute into a lined pan holding 341 Toxic Sludge cells. Compare a usable freshwater flush with a saline feed and an isolated tank. All starts use the shipped Workbench's default liquid policy.

| Bay, left to right | 648-cell source | Extra geometry or stock |
| --- | --- | --- |
| 1 | Water (3) | Open chute |
| 2 | Water (3) | A 576-cell bed of loose Salt (23), immediately under the feed |
| 3 | Brine (24) | Same open chute |
| 4 | Water (3) | Metal gate permanently spans the chute in this control |

In bay 1, water arrives in the pan by t16, 29 sludge cells remain at t32, and none remain at t48. In bay 2 the pan has no counted water through t64; at t96 it contains both 582 Water and 94 Brine and 51 sludge cells remain. By t128 the sludge is gone, and the pan contains 630 Water and 100 Brine. The salt bed delayed transport and made some brine, but did not replace the whole fresh charge. It is not a reliable shutoff or a way to make a pure brine stream.

Bay 3 has 36 Brine cells in the catch at t64 and the full 648 at t96. All 341 sludge cells are still present at t416, with no fresh water counted. Bay 4 also keeps all its sludge, but for a different reason: its pan never receives liquid at a sampled tick. Do not mistake a closed path for inactive chemistry. For a map, use a retained freshwater head when the mechanism needs to clear sludge and a separate catch or closed gate when it should remain intact.

The counts are occupied material cells, not volume, salinity, toxicity or a continuous-time trace. No purification, environmental, actor traversal or impact claim. Holds can be recreated or adjusted with ordinary Workbench painting; no scripted runtime gate or project modification.

Run `python make.py` to generate the plain 512x512 u16 material plane and suite input. Replay on native Classic Workbench `047a8d743f8f` via `Suite.gd` with `LIVING_ATLAS_ROOT` set to this directory. Leave `LIVING_ATLAS_FRAMES` empty for headless; give it an isolated output directory for the actual graphical Compatibility run. `verify.py <headless receipts> <graphical receipts>` checks identical native material readback and tick-zero reset, then prints the sanitized result. Digital release and future runtime versions may change the outcome. Raw planes and profile saves are not included here.

