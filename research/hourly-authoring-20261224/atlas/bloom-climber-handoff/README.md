# Bloom Climber: support handoff

The native fixture starts with three dry Bloom Climber seeds in each of
four isolated bays. It compares contact at launch with contact later on.
The roof is y200 and the long side rail starts at y210. The rail therefore
is not the same thing as the physical ceiling. All bays use the same
starting seeds, room boundaries and sample schedule.

| Bay | Bloom Climber cells t0 / 64 / 144 / 224 / 320 | Cells above y210 at t320 |
| --- | --- | --- |
| Three 73-cell side rails | 3 / 74 / 161 / 258 / 279 | 30 |
| Three one-cell footholds | 3 / 72 / 160 / 246 / 279 | 30 |
| No contact | 3 / 3 / 3 / 3 / 3 | 0 |
| One foothold per seed at t64 | 3 / 3 / 91 / 179 / 243 | 0 |

**Operate it.** Start with the fourth bay disconnected. Pause at t64 and
place three isolated one-cell Steel Plate supports at (412,283),
(437,283) and (462,283). Do not repaint the seeds one row above them.
In the exact paused edit the three new steel cells appeared and the plant
counts and extents did not change. Step to t96: the last bay has grown to
36 cells. Keep the third bay disconnected and reload the original setup
to reset the comparison.

A single useful footing per seed was enough to equal the continuous rail
in this shape by t320; both grew beyond that rail's top. Use disconnected
seed placements and add contact on demand for a visible growth start.
Do **not** rely on a short trellis ending at a walk gap to contain the
growth. The left and middle supported crops reached y202 under the same
roof and the delayed crop reached y212. Those are observed occupied
cells at these ticks, not biomass, expected growth times for other
setups, or a proof that removing supports later would stop it.

Run `python make.py` in a writable copy. Run `Suite.gd` using pinned native
Workbench `047a8d743f8f362712f8b4ebbdf8de6c606a5ba2` with
`LIVING_ATLAS_ROOT` set to the working directory. In the separate Classic
run use an isolated data profile and set `LIVING_ATLAS_FRAMES` to a
writable `Render` directory. `python verify.py` checks matching headless
and Classic reports, exact reset hashes, the confined edit, and four
frame hashes. The archive contains no native binaries, raw captures,
owner saves or generated setup planes.
