# Fairwater Through Gallery

Optional dry upper passage above the existing Fairwater street. From the eastern approach, use the stock Acrobat to launch onto the low access ledge and hop into the gallery. Keep west and drop from the open end to rejoin the original lower walkway. The street underneath remains available without jumping. The cistern and all six stock actor placements are unchanged.

## Reconstruction

This edit builds on [Fairwater Header Cistern](../fairwater-header-cistern/) at `c1cea5edb6da78ab13ee829c0b2c4cad5898e27b`. `candidate.json` is the ordered editable Play rectangle recipe, not a raw map or save. To regenerate that recipe, run `python make.py BASE_PLAY_U16 FAIRWATER_PARENT_RECIPE OUTPUT.json`; the script verifies both the pinned 8192×512 base and the exact parent Play bytes before adding the 14 gallery rectangles. The result adds 1,074 cells to prior air only, within x7368–7480 and y260–302. Use the same pinned Fairwater Workbench project and staging. `nearby-route.gd` is the focused native input witness; pass this candidate recipe as `SUTURE_DECK_RECIPE` with the existing Fairwater fixture data. Exact identities and marks are in [receipt.json](receipt.json).

## Verified crossing

In DevRig Godot 4.7 native Classic, Acrobat #4 reached the access ledge at t36 (x7475), landed inside the gallery at t67 (x7426), and reached the existing west walkway grounded at t229 (x7298), without reversing. This is an east-to-west native scripted crossing, not human play or proof of west-to-east entry. No live map or engine changes.
