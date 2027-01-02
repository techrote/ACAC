# Drain Before Spill

A flood can carry a floating contaminant over a low weir. This editable 512 ×
512 Workbench board asks whether opening a bottom drain *before* the spill
protects the downstream tray, and where the oil actually goes. All bays use
the same Metal walls, low crest, lined catch pit and initial dose of 360 Oil
cells. The dry bay starts empty of Water; the three wet bays each start with
1,664 Water cells. The drain slots are identical.

**Operate it.** Start paused on `DrainBeforeSpill`. Step to tick 16 and use
the Empty material plus Filled Rectangle to cut bay 3 from x272 through x313,
y313 through y317 (inclusive). Leave bays 1–2 alone. At tick 144, cut the
matching rectangle in bay 4 at x394 through x435, same y range. Each edit
removes 210 Metal cells from the paused plate. Reload the named start to reset;
save under a new name before making independent changes.

| Left to right | Downstream Oil at ticks 80 / 144 / 256 / 384 | Oil in lined pit at tick 384 |
| --- | ---: | ---: |
| Dry, sealed | 0 / 0 / 0 / 0 | 0 |
| Flooded, sealed | 24 / 81 / 139 / 180 | 0 |
| Flooded, drain at 16 | 0 / 0 / 0 / 0 | 357 |
| Flooded, drain at 144 | 22 / 70 / 75 / 75 | 271 |

The early cut protects the downstream tray in this fixture; it does not
separate oil from water. Nearly the entire Oil dose ends up with Water in the
lined pit. The late cut prevents much of the *additional* spill relative to
the sealed wet bay but does not clean what already crossed. Keep a lined pit
if adapting this detail, and use the early action as a level choice rather
than presenting the drain as a cleanup button. Rows are occupied game cells
in defined regions, not measured mass, volume or universal material rules.
Total Oil occupancy remains 360 in each bay at every sampled tick.

**Reproduce.** Run `python make.py` in a writable copy. Run `Suite.gd` with
the pinned Workbench 047a8d743f8f362712f8b4ebbdf8de6c606a5ba2 and
`LIVING_ATLAS_ROOT` set to the copy. Run once headless, then with Godot
Compatibility and `LIVING_ATLAS_FRAMES` set to its scratch `Render` folder.
`python verify.py` checks both native readbacks against the authored plate,
exact initial/reload material hashes, edit receipts and five real frame
hashes. The source is editable; the raw plate, private Workbench save and
capture PNGs are regenerated locally rather than tracked.
