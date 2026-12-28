# Fairwater Header Cistern

The Pressure Exchange now has working terminal machinery: an elevated header cistern, a sealed intermediate catch at deck level, and an under-deck settling tank. The cyan charge and striped bulkheads show where water is held and what to open. Two independent cuts give the operator a choice to hold the visible charge or drain it down. This is direct Workbench interaction, not an automated valve or a new actor mechanic.

## Rebuild and operate

Apply `python make.py <original-wide-play.u16> <pressure-exchange-recipe.json> <new-recipe.json>`. Reconstruct the exact parent with [Pressure Exchange](../east-pressure-exchange/) and its predecessors. The builder checks the 8192×512 original and the fully reconstructed parent before applying the new ordered rectangles. The 4,249 changed cells stay inside x8072–8141, y263–445. Rear planes, regular actor setup and camera are not changed by the recipe.

Approach on the original lower deck. In paused Workbench, erase precisely x8110–8127 / y308–314, then step or resume to put water into the deck-level catch. Keep the lower plug shut to inspect that stage. Erase x8108–8123 / y361–381 to empty the catch into the tank. The intended room remains to the east of the return point; the original upper bypass is not part of the water circuit.

Use `roundtrip.gd` with the same archived Workbench runtime and fixture as the parent. Point `SUTURE_DECK_RECIPE` at this recipe, `SUTURE_STOCK_RECIPE` at the Pressure Exchange recipe, and `CLASP_WIDE_PROOF` at a fresh output directory. The same script supports `SUTURE_MANUAL=1`, and `CLASP_RENDER=1` captures the three stages with the existing Classic renderer. For the dry-route regression use `nearby-route.gd` with the same recipe; it verifies the affected portion of the Pressure Exchange path on the new Play bytes. These procedures do not require a new binary or any live-map changes.

See the exact native receipt in `evidence.json`. Occupancy is sampled material cells, not conserved mass or a capacity rating. No human route, playable flood traversal, or automatic valve behavior is claimed. Raw canvases, screenshots and save files are not included.
