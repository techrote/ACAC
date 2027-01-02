# Morph Socket

Four banks of 48 identical one-cell gel sockets are held in hard steel carriers.
The active slot starts as Morph Gel (142). A Nano Feed cell (139) sits next
to it in every bank except the second, where a Steel Plate plug takes its place.
In the last two banks an adjacent Inhibitor Cell (148) sits in a pin slot;
in the first two that slot is ordinary Steel Plate (62). The geometry stays
occupied when exchanging a pin. This is a controllable branch-material label
and growth start, **not** a proof of load-bearing repair.

| Left to right | Branchite at 0 / 16 / 48 / 96 / 256 ticks | Feed and product at t256 |
| --- | ---: | --- |
| Fed, steel pin | 0 / 48 / 48 / 48 / 48 | 0 feed, 48 Nano Waste |
| No feed, steel pin | 0 / 0 / 0 / 0 / 0 | 48 gel, no Nano Waste |
| Fed, inhibited | 0 / 0 / 0 / 0 / 0 | 48 gel, 48 feed, no Nano Waste |
| Fed, inhibitor exchanged at t48 | 0 / 0 / 0 / 48 / 48 | 0 feed, 48 Nano Waste |

**Operate it.** Load `MorphSocket` and pause after 48 ticks. In the rightmost
bank use a one-cell Filled Rectangle to replace the pink pin at (396,214)
with Steel Plate, leaving the gel and feed alone. Repeat with x=396+11c
and y=214+11r for columns c=0–7 and rows r=0–5 if running the full bank.
Resume to see conversion. The native witness did the 48 replacements as
one paused edit, retaining the solid footprint. No gel, feed, or product
changed on that edit tick. Leave the third bank untouched to retain the
matched inhibition control. Reload the original start to reset.

This is useful as an opened repair cartridge, a construction lockout, or
a visual indicator that sufficient Feed is present. The test does not
separate anchor count or support orientation, establish a mechanical
strength, predict lifetime outside these pockets, or model real material
chemistry. The totals are occupied game cells in the sampled bays.

Rebuild with `python make.py` in a writable copy. Run `Suite.gd` using
Workbench 047a8d743f8f362712f8b4ebbdf8de6c606a5ba2 and
`LIVING_ATLAS_ROOT` pointing to that copy. For the independent native
Compatibility arm, set `LIVING_ATLAS_FRAMES` to its writable `Render`
subfolder. Run `python verify.py` to check both exact raw plane reload
hashes, the confined live pin edit, all material reads, and four frame
hashes. Raw saves and screen images are regenerated locally, not tracked.
