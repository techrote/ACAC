# Triage Intake
The eastern Suture apron now descends on a continuous dry grade through a low lintel, connects to the existing foundry ascent, and reaches a reinforced receiving landing at x6030. The Drifter keeps its eastern berth, raised onto a physical dock over the walking line. The former westbound trap can now be walked back out. This continues the existing Suture Service Deck; it does not replace the west route.

## Rebuild and play
- Use the archived 8192×512 Wide City Play plane with SHA-256 `9b2af2e11b021693c0608d18983bdecf73eeaf389b830bb108cb6dab8ee2727a`. In a clean working directory run `python make.py ARCHIVED_INPUT_DIR ../suture-service-deck`. The result is an ordered, editable rectangle recipe, not a copy of the map.
- Use the pinned archived Workbench with `res://scripts/clasp_wide_city_v3.gd`. Start `roundtrip.gd` as the scene tree script. Set `CLASP_WIDE_DATA` to the pinned fixture, `SUTURE_DECK_RECIPE` to `intake.json`, `SUTURE_STOCK_RECIPE` to the prior `deck.json`, and `CLASP_WIDE_PROOF` to a fresh output directory. `SUTURE_DECK_VARIANT=1` applies Intake; `0` replays the prior deck. Use isolated profiles.
- Set `SUTURE_MANUAL=1` to use ordinary controls rather than the scripted replay. Start as Acrobat in the east hall, walk right under the berth, then return from the receiving floor. No jump or boost was required for the verified route.

## Native witness
The prior deck reached x6030 eastbound but stalled at x5628 on the attempted return. With Intake, Acrobat started at the same x5440, reached grounded x6030 at tick 453 and returned grounded past x5440 at tick 965. The new grade is a combined terrain and berth change, not an isolated claim about any one edit. Six actors remained; engine, live map, and rear art were unchanged. The comparison uses the native Workbench input gateway, not human play.
