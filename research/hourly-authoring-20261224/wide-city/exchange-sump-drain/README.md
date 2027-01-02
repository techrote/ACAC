# Wide City | Exchange Sump Drain

This opt-in addition to Exchange Sump Bypass puts a finite water charge in the low road and builds an actual drain throat and lined receiver under it. The orange cap is eight cells wide and three cells thick, not a toggle with a scripted outcome. The earlier dry bypass, city spawn, six-actor roster and upper flight route are unchanged in their existing launchers. This variant introduces no engine changes.

**Operate it in Workbench.** Start paused at the chamber. In **Play** select **Empty** and the filled **Rect** tool, then erase only the orange cap, **x1949–1956, y399–401**. Play to watch the water descend through the narrow throat and collect below. Keep the cap in an otherwise identical run and the lower receiver stays dry. Reopen the start for another pass. Select the Scout or use the camera controls to return to the west approach for driving.

| Native Workbench sample | Tick | Cap cells | Occupied Water cells above the road | In the lower receiver |
| --- | ---: | ---: | ---: | ---: |
| Authored start | 0 | 24 | 975 | 0 |
| Run with cap closed | 121 | 24 | 1,079 | 0 |
| Immediately after paused cap edit | 121 | 0 | 1,079 | 0 |
| After resumed flow | 332 | 0 | 369 | 841 |

These are occupied cells in fixed sample rectangles, not volume or mass. The immediate edit does not move any water. The transfer and residual film are visible in DevRig's real Compatibility Workbench renderer.

## Source and replay

Run `make-drain.py` beside the exact `exchange-sump-bypass/bypass.json`, then apply `drain.json` **after** that parent overlay using the existing pinned 8192×512 Wide City baseline. `roundtrip.gd` checks the parent hash, takes `WIDE_DRAIN` and the existing Sump Bypass input paths, and runs the edited-cap witness through the Workbench. With `SUTURE_MANUAL=1`, it starts paused on the chamber and leaves the tool in the user's hands. Use an isolated profile. Omitting `WIDE_DRAIN` leaves the old geometry alone. The checked-in recipe and evidence contain no flattened city, private paths, saves, or captures.

After opening the drain, the stock Scout drove east from the west approach to (2030.462, 380.0985) with right-only native input, without jump or teleport. This crossing was headless; the drain itself was also tested with the renderer. See evidence.json.
