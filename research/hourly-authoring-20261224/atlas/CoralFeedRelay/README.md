# Coral Feed Relay

Four unlettered bays test whether a finite feed unloads at the inlet and
can pay for renewed growth at a separate receiving end. This is a fixture
for the fictional CyberSand material rules, not a biological experiment.

**Operate it in Workbench.** Reconstruct the 512 × 512 material plane with
`python make.py`, load it as a named setup in the pinned Classic Workbench,
and step to turn 128. While paused, paint exactly one Nano Feed cell at
(35,283), (157,283) and (448,283), in that order. The third bay stays
unfed. Then resume or step forward and watch the receivers. The receiver
in the fourth bay is only two conduit cells from its inlet. Reload the
original setup for an exact reset.

| Bay | Turn 0 | 64 | 128, before feed | 160 | 208 | 288 | 416 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Intact, 49-cell line | 1 | 71 | 92 | 92 | 92 | 117 | 121 |
| Three-cell gap, same far inlet | 1 | 69 | 91 | 91 | 91 | 91 | 91 |
| Intact, no feed | 1 | 64 | 78 | 78 | 78 | 78 | 78 |
| Short, 2-cell receiver segment | 1 | 66 | 78 | 104 | 127 | 127 | 127 |

Numbers are occupied Lumen Coral cells, not biomass, resource units,
light emitted, or reaction rates. The initial colonies differ, so use
each bay's own pre-edit count. All three inlets turn their single pellet
into Nano Waste by turn 160, even the disconnected one. Inlet consumption
alone is therefore a bad indication that a remote endpoint is working.
The short receiver gains 49 cells; the intact long one gains 29, first
observed between turns 208 and 288; the interrupted and unfed controls
do not grow past their pre-edit counts. This is evidence of paid
regrowth under this arrangement, not an exact measurement of packet
speed, potential loss, light transmission, or universal bridge span.

**Reproduce.** With the same pinned native Workbench
`047a8d743f8f362712f8b4ebbdf8de6c606a5ba2` (Godot 4.7), use
`--script /absolute/path/to/Suite.gd` and set `LIVING_ATLAS_ROOT` to the
working directory. First run headless; in a second isolated run select
Classic and set `LIVING_ATLAS_FRAMES` to its writable `Render` folder.
`python verify.py` checks parity, the paused edit, the controls, capture
hashes, and exact-same full 512² material-plane reset. Raw frames, saved
setups and generated planes are not tracked.
