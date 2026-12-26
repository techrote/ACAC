# Seed Contact

Four matched dry 512×512 CyberSand Workbench pockets on the pinned Compatibility evaluator (Workbench 047a8d743f8f). Four seeds start just above sand. The barrier arm adds a single plain-wall row between seed and sand; the unseeded control has the same sand and no seed; the Plant reference starts with four pre-placed Plant cells at the same positions. No water or other additives in any arm.

| Pocket | Seed cells, t0 / 8 / 16 / 40 / 96 | Plant cells, t0 / 8 / 16 / 40 / 96 |
| --- | --- | --- |
| Seed over open sand | 4 / 4 / 4 / 1 / 0 | 0 / 4 / 17 / 23 / 60 |
| Wall row blocks contact | 4 / 4 / 4 / 4 / 4 | 0 / 0 / 0 / 0 / 0 |
| Sand alone | 0 / 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 / 0 |
| Planted reference | 0 / 0 / 0 / 0 / 0 | 4 / 20 / 83 / 103 / 103 |

Matched 1440×900 native Compatibility framebuffer samples show the small pink seeds becoming four distinct green stalks, including visible blooms; the blocked line stays bare. The Plant reference takes off earlier. These are occupied material cells in the sample crop, not a real-world chemistry or growth claim. The wall fixture isolates access to sand but also changes the support material; this does not establish which other supports permit germination.

`make.py <fixture directory>` writes the exact starting planes. Run `Suite.gd` against the matching Godot project with `LIVING_ATLAS_ROOT` set to that directory; use a fresh profile for each run. Leave `LIVING_ATLAS_FRAMES` unset for headless, then set it to a new `Render` directory inside the fixture directory for Compatibility. Run `verify.py <fixture directory>` for exact native/headless crop parity, zero Water in every sample, whole-plane tick-zero reset identity, and the twenty frame hashes. Only source and sanitized hashes/counts are tracked.
