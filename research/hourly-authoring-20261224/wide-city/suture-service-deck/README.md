# Suture Service Deck

An editable, two-way connection between the east hall and the lower Suture approach. The original upper landing ended in a 21-cell step. The variant carries the deck out of the existing ramp, adds a level crossing beneath the girder, and grades it down onto a continuous apron. The Drifter is parked farther east, outside the choke point. The existing lower ascent and the six-actor roster remain. Actor physics, the archived Play plane, rear artwork and the live map are not changed.

## Rebuild and play

- Use the archived 8192×512 Wide City fixture with Play SHA-256 `9b2af2e11b021693c0608d18983bdecf73eeaf389b830bb108cb6dab8ee2727a`. `deck.json` is an ordered rectangle recipe (x, y, width, height, material ID); it edits 910 Play cells. The expected Play SHA-256 after applying it is `94c63b7b90da218c825ce5abccfe98f4e1b428b96ee7d1395490a7356cef7715`.
- `python make.py ARCHIVED_INPUT_DIR` regenerates the recipe from the pinned `wide-play.u16`. It does not overwrite the map. Run it in a working directory where writing `deck.json` is intended.
- With the archived Workbench containing `res://scripts/clasp_wide_city_v3.gd`, start `roundtrip.gd` as the scene-tree script. Set `CLASP_WIDE_DATA` to the pinned fixture directory, `SUTURE_DECK_RECIPE` to the recipe, `CLASP_WIDE_PROOF` to a fresh output directory, and `SUTURE_DECK_VARIANT=1`. Use `0` for unchanged Play and original parking. For the graphical replay set `CLASP_RENDER=1`; `CLASP_WIDE_CANDIDATE=1` selects the existing mounted rear layer for presentation, not terrain. Use an isolated profile.
- Set `SUTURE_MANUAL=1` to hand control to the stock Workbench sampler instead of running the scripted route. Acrobat starts in the east hall; use Left/Right or A/D. Walk left to the low hall and turn back. No jump or boost is required for the tested line.

The scripted test starts at x5460 in the east hall, uses the normal Workbench action gateway, turns at grounded x5070, and passes grounded x5440 on return. It does not spawn at the lip, teleport, or patch the engine. Both passes checked the same route in native headless and in Compatibility on GTX 1650 SUPER. This is not human play or a certification of the route for other actors. No full map bytes, captures or player saves are included.

