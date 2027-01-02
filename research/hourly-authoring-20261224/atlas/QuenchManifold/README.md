# Quench Manifold

Two editable 512×512 Workbench starts contrast Basalt Columns (100) and Obsidian (101) as replaceable 392-cell trough linings in the pinned Windows native runtime. Each board has four unlabeled bays, left to right: vent open with water over lava; vent sealed with the same inputs; vent open with lava only; vent open with water only. The first two differ at the sealed roof opening, not at the input pools. Start paused, step or play, then **Load start** for the original state.

**Read the sequence:** water falls into the trough, contact grows stone in the basin and turns some water to vapor, then the open riser carries that vapor past the roof into the hood. Closing the roof contains it without stopping the reaction below. Removing either input prevents stone formation. The upper hood stayed dry through tick 144; this is not a condensate collector.

| Lining | Stone below, open / sealed | Steam above, open / sealed | Dry lava bay at tick 144 | Water-only liner left |
|---|---:|---:|---|---:|
| Basalt Columns | 79 / 79 | 38 / 0 | 321 of 392 liner cells left; lava cells 420 → 491 | 392 |
| Obsidian | 58 / 64 | 106 / 0 | 125 of 392 liner cells left; 267 molten-glass cells, lava occupancy stayed at 420 | 392 |

The dry-lava arm separates material change from water quenching. In this fixture, switching the liner changes the process, not just the trough color. Think of Obsidian as a sacrificial charge if you want molten glass here, not a permanent lining. The table counts occupied tagged cells, not fluid mass or material properties outside the tested conditions.

Rebuild with `python make.py` in a writable copy of this directory. `suite.json` gives the expected input hashes. `Suite.gd` accepts `LIVING_ATLAS_ROOT` pointing to that directory, optional `LIVING_ATLAS_SELECT` naming one board, and optional `LIVING_ATLAS_FRAMES` for a private capture folder. Run it against the pinned native Workbench `047a8d743f8f362712f8b4ebbdf8de6c606a5ba2`. The runner uses the real setup save/load and paused Step paths. Compare the headless and Compatibility/GTX 1650 SUPER receipts with `python verify.py`: five matching snapshots per board, full material-plane reset, and four captured ticks per board, with representative visual inspection. Reset covers the material plane, not every hidden state. Raw captures and owner saves are not included.
