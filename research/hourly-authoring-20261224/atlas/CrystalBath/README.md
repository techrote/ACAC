# Crystal Bath: seeded conversion, not spontaneous precipitation

Three matched 512 x 512 Workbench pockets have a sealed 70 x 42 interior:

| Pocket | Centre cell | Surround |
| --- | --- | --- |
| QuartzBath | Quartz Crystal (122) | Crystal Solution (161) |
| UnseededBath | Plain Wall (1) | Crystal Solution (161) |
| QuartzDry | Quartz Crystal (122) | Empty |

Samples at ticks 0, 8, 16, 40, 96: the seeded bath had 1, 5, 10, 30,
and 158 Quartz cells; Crystal Solution fell from 2,939 to 2,782.
The total of the two IDs stayed 2,940. The wall control kept all
2,939 Solution with no Quartz; dry Quartz remained one cell. The
isolated GTX 1650 SUPER Compatibility captures show bright branching
fingers in cyan fluid by tick 96, against a visually unchanged wall
control and dry seed. This is in-game material conversion in one
sealed fixture, not a claim about real crystallisation, temperature,
concentration or unbounded growth.

Use make.py to generate a disposable suite and invoke Suite.gd through a
compatible native Workbench (validated build 047a8d743f8f). Set
LIVING_ATLAS_ROOT to the generated suite directory, leave LIVING_ATLAS_SELECT
empty for all cases, and set LIVING_ATLAS_FRAMES to its Render directory
only for the isolated graphical run. Headless and 1440 x 900 captures
use the same starting planes and exact ticks. verify.py compares the
recorded crop and whole-world reset hashes and validates the 15 PNGs.
Only sanitized evidence, recipes, and source are tracked here.
