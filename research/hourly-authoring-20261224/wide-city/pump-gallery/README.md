# Pump Gallery

Condensate Return now leads through its west wall into a working-space-shaped maintenance gallery. The existing dry deck feeds into a lower access corridor; a shallow amber service slope leads to grounded footing on the raised pump deck above a separate water basin. Turn back east, walk back down from the deck, and climb the existing Filter Service Switchback to Intake Overlook. This is a destination reached through the preceding rooms, not an isolated room spawn. An unchanged render is not a traversal result.

The delta is applied after the Condensate Return recipe. Omit it to recover that exact earlier route. It uses material IDs from the pinned Wide City evaluator and keeps the same Play baseline, six installed actors, actor mechanics and input bindings. No raw private map or framebuffer is stored here.

For replay, use the same archived Workbench and parent recipes as Condensate Return. Set `WIDE_PUMP_GALLERY` to `pump.json` and set `WIDE_NO_JUMP=1`, `WIDE_LOWER_ROUTE=1`, `WIDE_ASCENT_ROUTE=1`, `WIDE_CONDENSATE_ROUTE=1`, `WIDE_PUMP_ROUTE=1`. The no-jump flag suppresses the old upper-trench approach jumps, not the Switchback return. The script drives Acrobat #4 using the normal native control path. It does not teleport or certify human play.
