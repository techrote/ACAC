# Split Casting Mold

Four independent banks of 24 small Copper Pipe (69) molds show when molten
glass will set in this pinned game build. The shape is a genuine editable
cavity. The left bank begins with two isolated one-cell beads per mold.
The two middle banks use three connected molten cells per mold. The last
starts split but holds a Lava cell beside only the left bead. Casts are not
automatically load-bearing objects; no strength or temperature was measured.

| Bank | Molten Glass / Glass at t768 | Molten Glass / Glass at t1024 |
| --- | ---: | ---: |
| Split before starting | 0 / 48 | 0 / 48 |
| Continuous charge, unedited | 72 / 0 | 72 / 0 |
| Continuous until the t96 divider edit | 48 / 0 | 0 / 48 |
| Split with Lava next to the left bead | 24 / 24 | 24 / 24 |

**Operate it.** Load `SplitCastingMold` and pause at tick 96. In the third
bank paint Copper Pipe into a single center coordinate (279,222), using a
one-cell Filled Rectangle. Leave the two adjacent beads alone. For the
full bank repeat at x=279+13c and y=222+15r, c=0–5 and r=0–3. Resume and
inspect at ticks 768 and 896. The native operated witness placed all 24
pins in a single paused edit. This deliberately replaced 24 molten
connector cells; the 48 side beads did not immediately change to Glass.
Reload the named start to get the original charge back.

**Authoring takeaway.** Separate the casting cells if you need them to
set. A connected three-cell charge stayed molten throughout this fixture.
A nearby hot neighbor also kept its bead molten even though the matched
other side had already set. The copper mold retained its measured
material occupancy through that contact and the operated cavity retained
the added pins. This is a usable small in-game casting cartridge, not a
claim of exclusive copper thermal properties, general structural
strength, real cooling rates, or conservation of material mass.

Rebuild with `python make.py` in a writable copy. Run `Suite.gd` against
Workbench 047a8d743f8f362712f8b4ebbdf8de6c606a5ba2 with
`LIVING_ATLAS_ROOT` set to the copy; for a separate isolated Compatibility
run also set `LIVING_ATLAS_FRAMES` to the copy's writable `Render` subfolder.
`python verify.py` checks exact headless and rendered material readbacks,
the confined edit, full starting-plane reload and five native frame hashes.
Private Workbench saves and screen captures are not checked in.
