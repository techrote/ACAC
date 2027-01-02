# Fire Chase: what a ceiling opening lets through

Two editable boards compare a vertical service chase with an offset opening, a solid ceiling and an unlit copy of the aligned chase. The lower oil sump, upper oil trays and timber witness are otherwise matched. One board uses ordinary Wood (7), the other Cedar Shingles (89).

**Use it in Workbench.** Run the authored start from paused and watch the four bays together. In the left bay flame passes through the floor opening and smoke reaches the roof. In the second bay the fire spreads under the floor, but the opening is off to the side; the third bay has no opening and the fourth has no fire starter. Reload to restore the start. To try a different building detail without altering the control, load a copy and use Empty with Filled Rectangle to move or widen an opening in the three-cell ceiling at y=263–265. The first bay's cut is x=48–68; the second bay's cut is x=213–233. Use Metal to close the old cut.

| Above the ceiling | Aligned | Offset | Sealed | Aligned, unlit |
|---|---:|---:|---:|---:|
| Fire cells, tick 80 | 6 | 0 | 0 | 0 |
| Fire cells, tick 144 | 58 | 0 | 0 | 0 |
| Fire cells, tick 256 | 49 | 0 | 0 | 0 |
| Smoke cells, tick 256 | 625 | 5 | 0 | 0 |
| Wood or cedar roof cells, tick 256 | 752 | 752 | 752 | 752 |

Both boards gave the same figures. Moving the opening changed where flame reached, not just how much smoke escaped. Oil movement alone is **not** proof of burning: the aligned unlit bay had 53 upper Oil cells at tick 256, compared with 63 in its lit twin, because oil could drain through the opening. No burn-through, long-term fire rating or general claim about every offset chase follows from this demonstration. Counts are occupied cells, not mass.

Run `python make.py <scratch>`. Point `LIVING_ATLAS_ROOT` at that directory and run `Suite.gd` on the pinned 047a8d743f8f Workbench: first headless, then in an isolated Compatibility profile with `LIVING_ATLAS_FRAMES=<scratch>/Render`. Copy `verify.py` into the scratch directory and run it there. Both native runs matched every sampled material plane and exact whole-canvas reset. Eight rendered captures are recorded by hash, not published. Wood moves from staged to native-render verified (107/197 entries) as a directly observed intact roof witness, not as a verified igniter or fire-stop.
