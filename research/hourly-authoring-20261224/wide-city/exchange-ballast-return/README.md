# Wide City | Exchange Ballast Return

Close the existing Pump Hall–Exchange connection into a circuit. The straight eastern Counterflow rise still takes Drifter #5 to the upper gallery. Keep left to enter the new west return: descend to a wide offset catch bay, cross it, then drop through the second throat and rejoin the lower Pump approach. The return rewards braking and lateral corrections between drops rather than staying centered in the long vertical shaft. The shelves, shrouds and catch walls are actual editable Play-layer cells.

Install the parent Counterflow recipe first, using the verified Suture/Wide City plane and existing overlays. For this practice circuit the eastern shutter starts open, exactly as in the earlier installed-open practice. Apply the Ballast Return delta by setting WIDE_BALLAST_RETURN to ballast-return.json and WIDE_COUNTERFLOW_OPEN=1. make-ballast-return.py regenerates the source against the exact parent counterflow.json. In the isolated practice launcher the existing Drifter starts near x2181 y340 in lower Pump Hall. Nothing changes the default entry, saved actor roster, stock movement or live build.

The recipe keeps all edits above y349. It does not touch any of the 31,571 authored Sump Bypass/Sump Drain cells. Neither the lower ground controls nor the previously refused live shutter cut is claimed to be retested or fixed here. Playback uses the original six actors and the normal Workbench physical input bridge, not teleporting or moving the actor after installation.

For the scripted witness, apply replay.patch with git apply --unidiff-zero to a copy of the published Exchange Counterflow roundtrip.gd (from the adjacent recipe), then use that fixture with both overlays enabled. The patch adds this test path without replacing the earlier Counterflow witness.
## Verified drive

The rendered Drifter started at (2181, 340), reached the upper gallery in 755 ticks, then took both new doglegs and returned to (2178.3, 338.3) in 949 more ticks. The independent headless route ended at the same coordinates with the same 949 return ticks; ascent took 753 ticks. This is normal native steering through both physical shafts in an isolated Workbench, not a human playthrough or a claim that the two rendering profiles matched on every tick.
