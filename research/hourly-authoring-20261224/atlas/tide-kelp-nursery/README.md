# Tide Kelp Nursery

A four-bay flood nursery keeps kelp out of an unwatered space and grows it after
a player opens the feed. Each 512 x 512 fixture starts with three separated
Tide Kelp cells per bay, on stepped pedestals straddling the expected waterline.
Left to right: open freshwater, open brine, closed freshwater control,
and freshwater admitted by the player. All upper tanks start at the same dimensions.

| Bay | Tide Kelp cells at t0 / 64 / 144 / 224 / 320 | Highest kelp at t320 |
| --- | --- | --- |
| Freshwater open | 3 / 11 / 63 / 149 / 225 | y201 |
| Brine open | 3 / 4 / 4 / 54 / 115 | y217 |
| Freshwater, closed | 3 / 3 / 3 / 3 / 3 | y268 |
| Freshwater, opened at t64 | 3 / 3 / 21 / 81 / 176 | y214 |

**Operate it.** Step to t64 and keep the world paused. In the fourth bay only,
erase the three 5 x 3 Copper plugs: x411-415, x435-439 and x459-463, all
at y217-219. The fixture used one exact, row-major 45-cell edit. The closed
third bay retains its plugs. No material changed during the edit except
those plugs. Resume; by t96 the opened bay has 1,732 Water cells below
the divider and by t144 contains 21 kelp cells. Reload the original start
to reset.

These results count occupied cells, not liquid volume or biomass. The
brine-fed stand filled more slowly in this layout, but the brine also
descended more slowly: this does not isolate a salinity effect. Give the
seeds both an inlet and empty growth space. A separate headless pilot with
all seeds on the submerged floor did not grow during the same window,
despite admitted liquid; this design deliberately places them near the
expected waterline. It does not establish universal depth cutoffs.

Run `python make.py` in a writable copy to create the exact plane and recipe.
Run `Suite.gd` with the pinned Godot 4.7 Workbench
`047a8d743f8f362712f8b4ebbdf8de6c606a5ba2` and set `LIVING_ATLAS_ROOT`
to that directory. Repeat under Classic with an isolated profile and
`LIVING_ATLAS_FRAMES` pointing at its writable `Render` subdirectory.
`python verify.py` checks identical headless and graphical material receipts,
the confined edit, an exact full-plane reset, and four frame hashes.
Only the recipe, harness and sanitized evidence are tracked.
