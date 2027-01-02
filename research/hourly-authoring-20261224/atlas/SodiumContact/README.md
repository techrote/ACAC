# Sodium, Salt and Wall at the waterline

Six independent 512 × 512 CyberSand pockets place equal 64-cell specimens in the same tray, dry or with the same finite Water overlap. There is no painted Fire or Steam at the start. The pinned Workbench 047a8d recipe runs on native Wave Flow. Use make.py to generate the private planes and suite.json, Suite.gd to sample, and verify.py to check both run paths. The comparison is of game materials and occupied pixels, not real chemistry or conserved fluid mass.

| In-game specimen and condition | t0 | t2 | t8 | t32 | t96 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Sodium, dry | 64 | 64 | 64 | 64 | 64 |
| Sodium, Water overlap | 64 | 56 | 35 | 0 | 0 |
| Salt, Water overlap | 64 | 54 | 13 | 0 | 0 |
| Brine in the wet Salt tray | 0 | 20 | 102 | 128 | 128 |
| Steam in the wet Sodium tray | 0 | 8 | 30 | 87 | 0 |

Wet Sodium gives a small orange flare at t8 and a larger plume at t32 (41 Fire, 87 Steam, 23 Smoke in the crop). Salt in the same tray makes Brine without those products. Wall stays at 64 in both starts, and dry Salt also stays at 64. The wet Sodium condition is useful as a visible contact-trigger demo, not evidence of a remote trigger, exact reaction time, or sustained flame outside this sample.

Thirty actual GTX 1650 SUPER Compatibility frames, sampled at ticks 0, 2, 8, 32 and 96. All samples agree with headless native material reads; all saved starts restore the full exact authored 512² material plane. Screenshots and raw planes are private; the committed summary holds observations and fingerprints only.
