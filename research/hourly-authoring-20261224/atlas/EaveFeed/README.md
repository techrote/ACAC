# Eave Feed: water dose is not water delivery

Two editable Workbench boards replace the earlier barrier comparison with four live starts under the same eave, first in Oak Timber and then in Thatch. Every bay begins with the same 510 Fire cells, oil shelf, roof and open metal header. From left to right:

1. Dry fire (positive spread control).
2. 800 water pixels on the floor, below the oil.
3. 2,600 water pixels already on the floor.
4. The same 2,600 water pixels in the header, released by gravity through its left outlet as soon as Play starts.

| Tick | Dry far-side fire | 800 floor far-side fire | 2,600 floor far-side fire | 2,600 header far-side fire | Header-arm water still above eave |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 | 2,600 |
| 16 | 0 | 0 | 0 | 0 | 2,343 |
| 64 | 39 | 36 | 1 | 43 | 2,118 |
| 144 | 44 | 31 | 13 | 32 | 1,797 |
| 256 | 12 | 21 | 0 | 0 | 1,318 |
| 384 | 7 | 13 | 0 | 0 | 829 |

Both roofs gave the same fire and header-water counts in this setup. A deeper floor prefill reduced early far-side fire; putting the same starting amount in the narrow header did not. At tick 384 the third and fourth bays still had 4 and 20 Fire cells, respectively, so neither is a full extinguishment result. The shallow floor fill also let fire spread. In the rendered board the tank stream descends beside the oil shelf and some water crosses the upper roof; most water starts far from the ignition. The earlier [Eave Quench](../EaveQuench/README.md) test used a deeper fill touching the starter and reached zero Fire by tick 256. Neither fixture establishes a universal cutoff.

Counts refer to sampled occupied material cells, not mass or temperature. Far-side Fire is counted at x ≥ bay start + 62. Header-arm water counts include all Water cells above y=235 in that bay, not just cells still within the tank wall.

## Replay and edit

Generate native material planes with `python make.py <scratch>`. Use CyberSand Workbench `047a8d743f8f` with `LIVING_ATLAS_ROOT=<scratch>` and `--script Suite.gd`. For the separate Compatibility capture set `LIVING_ATLAS_FRAMES=<scratch>/Render`, create that folder, and record its Godot log as `native-render.log` there. Run `python verify.py <scratch>` to check both runs' crops at identical ticks and exact restoration of the full 512 × 512 plane. Only source and sanitized counts are tracked.

Load **OakTankFeed** or **ThatchTankFeed** in Workbench and press Play to let the header drain. Save a copy before changing it. A useful follow-up is to compare the existing left outlet to a faster opening that actually directs flow through the starter region; keep dose and geometry else unchanged, and do not count water running past the fire as successful delivery.
