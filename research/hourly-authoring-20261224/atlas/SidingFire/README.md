# Siding fire witness

Eight matched 512 × 512 pockets per contact position compare Cedar Shingles (89), Cardboard (93), and Plain Wall (1) with no ignition or 160 authored Fire cells. The lower-contact run also includes Wood (7), and the upper-contact run includes Oil (16) as a positive reaction control. Samples: turns 0, 8, 32, and 96. Same specimen rectangle (32 × 12), trench and wall material. The ignition stripe directly touches the starting specimen from above or below.

| At turn 96 | Specimen cells still in the original rectangle | Fire / Smoke cells in sampled pocket |
|---|---:|---:|
| Cedar/Cardboard, fire underneath | 384 each | 160 / 0 |
| Cedar/Cardboard, fire above | 384 each | 161 / 4 |
| Wood, fire underneath | 384 | 160 / 0 |
| Wall, fire above or below | 384 | 160 / 0 |
| Oil, no ignition (upper-contact pair) | 108 | 0 / 0 |
| Oil, fire above | 116 | 248 / 152 |

All non-ignited solids retain all 384 cells. Oil also pools without ignition, so loss from its original footprint is not burn-through; both Oil crops still contain 384 Oil cells at turn 96. These are material occupancy counts, not mass. The lower flame spreads around the sides even while Fire cell count stays unchanged. The upper flame clears the siding and rises; the cedar checks and cardboard corrugations stay visually intact. The source-aware Oil control confirms additional Fire and Smoke are observable in this setup. The siding is useful as a fire-adjacent visual example, **not a demonstrated burn-through support or trigger**. Nothing here establishes universal flammability or long-term resistance.

## Reproduce

Use an empty scratch folder. Run `python make.py <scratch> bottom` or `python make.py <scratch> top` with the pinned Workbench. Set `LIVING_ATLAS_ROOT` to the scratch folder, then run `Suite.gd` once headless and once under Compatibility in a separate isolated profile. For Compatibility set `LIVING_ATLAS_FRAMES` to an existing `<scratch>/Render` folder and log to `<scratch>/Render/native-render.log`. Then run `python verify.py <scratch> <summary.json> bottom` (or `top`). The two saved manifests record exact input hashes. The receipts contain crop parity, full-plane reset hashes, and frame hashes; no raw planes or captures are in Git.
