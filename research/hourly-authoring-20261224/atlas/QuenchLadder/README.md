# Quench Ladder

An editable two-stage Workbench board compares Glass Block (120) and Ceramic Tile (70) as the floor of a trough. An upper reservoir and two sets of step baffles feed a lower reaction bay. In both boards, the four bays from the left are open with water and lava, sealed with identical inputs, open with lava only, and open with water only. The first and second differ only in the feed port. This extends Quench Manifold: the roof here controls **whether water reaches the reaction**, not only where steam goes afterwards.

**Try it.** Load either start, then Step or Play. Watch the first bay pass water down the ladder while the second holds it upstairs. To try the failed configuration as a working one, load a copy, remove the second bay's feed-port plug with a Filled Rectangle of Empty (x=179..206, y=253..256), then play. The prebuilt open and sealed arms are the measured witnesses; that live edit is a way to explore, not part of the comparison. Load start restores the authored board.

| Trough floor, tick 144 | Floor left, open / sealed / dry heat / cold | Stone below, open / sealed | Molten glass, sealed / dry heat |
|---|---|---|---|
| Glass Block | 0 / 0 / 0 / 350 | 0 / 0 | 350 / 350 |
| Ceramic Tile | 350 / 350 / 350 / 350 | 77 / 0 | 0 / 0 |

Water reached both open hot bays and steam rose above the feed level (33 Glass / 41 Tile cells at tick 144). The water-only bays had no sampled steam. Wet and dry heated Glass lost the entire original floor by tick 32; sealing the feed does not protect it from the lava already in the trough. Ceramic Tile remained in place and visibly kept a segmented floor. At tick 144 the open Tile bay had 499 Lava cells compared with 576 in its sealed and dry controls. These are occupied material cells and only apply to this setup; they are not fluid-mass, temperature, insulation or real-world material claims.

Rebuild in a writable copy with `python make.py`. Set `LIVING_ATLAS_ROOT` to that directory and run `Suite.gd` with the native Workbench pinned at `047a8d743f8f362712f8b4ebbdf8de6c606a5ba2`. The graphical pass uses `LIVING_ATLAS_FRAMES` pointing to its scratch Render directory. `python verify.py` checks five matched native/graphical material readbacks per board, exact whole material-plane reset, and records eight private screenshot hashes. Start/final rendered comparisons were inspected in the isolated DevRig Workbench. No raw maps, owner saves or images are published.
