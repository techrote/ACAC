# Condenser District

Pump Gallery and Condensate Return now share an upper dry bridge as well as their existing lower service halls. The new layer has a west drive hall, a transfer bridge, and an east service bay. Two open lifts connect it to the lower rooms while retaining the deck, service grade and sump below.

'district.json' is an editable foreground rectangle recipe, applied after 'pump-gallery/pump.json'. Use the same pinned Wide City baseline and existing recipe chain as that prior milestone. The harness checks the parent recipe hash before applying. Set WIDE_DISTRICT to the new recipe and run roundtrip.gd on the pinned desktop Workbench. Manual mode retains the six published actor placements; the native witness starts the existing Drifter in the east Condensate room for the focused loop. The harness uses the normal actor input gateway, not position assignments after play starts.

The native Drifter flew from the east room through the lower hall, rose through the west lift, crossed the dry upper bridge and descended through the east lift. All nine milestones passed with the six-actor setup. This is scripted native input, not a human playtest. Rendered receipt passed: True. No engine, default build, or accepted baseline changes.
