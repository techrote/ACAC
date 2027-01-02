# Chalk and quicklime: shallow-water pocket

Four identical 16×18 specimens (Quicklime Block 108, Chalk Block 99, Rock Salt Block 106 and Wall 1) sit in separate 512×512 Workbench cups. Each has a dry arm and a wet arm, filled with the same 1,242 occupied Water cells in contact with the specimen. The cup uses Metal, leaving the Wall count specific to the specimen. Rock Salt is a comparison, not a dissolving positive control.

| At ticks 0 / 8 / 32 / 96 | All four materials |
| --- | --- |
| Specimen cells, dry and wet | 288 / 288 / 288 / 288, same occupied positions |
| Water cells, dry | 0 / 0 / 0 / 0 |
| Water cells, wet | 1242 / 1242 / 1264 / 1266 |

Chalk reads as pale coursed tiles; quicklime reads as a finer stippled block. The waterline and basin flow shift below both without opening the block or producing a new visible material. Use the two as distinct static surfaces in this setup; do not assume a water-triggered transformation for a puzzle without testing its actual conditions. Occupied Water cells are not mass. No chemistry, auxiliary heat, long-run durability, or other stimuli are inferred.

Run `python make.py <scratch>`, then the installed native Workbench project using `--script <path-to-Suite.gd> --audio-driver Dummy`, with `LIVING_ATLAS_ROOT=<scratch>` and a fresh user-data profile. Run once with `--headless` and no `LIVING_ATLAS_FRAMES`; run again using Compatibility at 1440×900 with a separate profile and `LIVING_ATLAS_FRAMES=<scratch>/Render` (create that folder). `python verify.py <scratch>` emits the evidence. Verified on Godot 4.7 with Rapier2D 0.35.2 and the GTX 1650 SUPER Compatibility path. All 32 captures came from the graphical Workbench; whole material planes were checked at start and reset and all sampled materials agreed with the native headless run. Captures and private Workbench saves are not checked in.
