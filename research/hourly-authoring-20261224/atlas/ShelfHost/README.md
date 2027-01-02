# Shelf Fungus needs the right host

For a wall face that grows its own brackets, plant one Shelf Fungus cell (194) touching a vertical Wood column (7). The seeded Plain Wall and unseeded Wood controls match the geometry and packed-earth floor. They separate a colonizable host from a wall that merely looks supporting, and check that the host does not grow a colony on its own.

The 512 × 512 fixtures adapt the native layered-deadwood test placement. Read the 123 × 170 crop from (206, 270). The crop does not cover the whole Wood column, so the counts are not a total-volume or resource-balance claim. The result qualifies these authored starts and sampled ticks, not every kind of wood or a general growth speed.

## Repeat the witness

1. Run `python make.py <scratch>` to regenerate the exact starts.
2. Run `Suite.gd` through the normal CyberSand Workbench entry point in the pinned `047a8d743f8f362712f8b4ebbdf8de6c606a5ba2` evaluator. Use isolated profiles and `LIVING_ATLAS_ROOT=<scratch>`. Run headless first, then Godot Compatibility at 1440 × 900 with `LIVING_ATLAS_FRAMES=<scratch>/Render` and the log at `Render/native-render.log`.
3. Run `python verify.py <scratch>` to compare the native crop at each tick across both sessions and to verify start and reset hashes for the complete material plane.

The repository preserves the recipe, test and sanitized digest receipt, not private saves or frame files.

## Observed in the pinned build

| Start | Shelf Fungus cells at t0 / 128 / 512 / 1536 | Top of fungus at t1536 |
| --- | --- | --- |
| Wood with adjacent Shelf Fungus | 1 / 2,334 / 2,651 / 2,651 | y=283 |
| Plain Wall with adjacent Shelf Fungus | 1 / 64 / 64 / 64 | y=395 |
| Wood without Shelf Fungus | 0 / 0 / 0 / 0 | No colony |

The seeded Wood face produces ascending orange brackets, while Plain Wall still permits a little growth near the seed without turning into a comparable vertical shelf. Wood in the measured crop drops from 5,120 to 3,271 cells when seeded and stays at 5,120 in the unseeded control. The visible bracket size stops increasing between the final two samples, but Wood is still changing, so do not treat that as a completely settled state.
