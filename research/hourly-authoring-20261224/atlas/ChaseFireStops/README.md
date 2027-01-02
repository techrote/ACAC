# Chase Fire Stops

Two editable Workbench boards extend Fire Chase from openings to building stock. The four bays share the same lower oil sump, aligned 21×3 chase, and upper oil and timber witnesses. Bay 1 is open and lit; bays 2–3 have fitted inserts and are lit; bay 4 is open but has no starter.

| Board | Bay 2 insert | Bay 3 insert | Fire above floor at tick 144 (bays 1–4) | At tick 256 |
|---|---|---|---|---|
| Masonry | Red Brick (43) | Lime Plaster (44) | 58 / 0 / 0 / 0 | 49 / 0 / 51 / 0 |
| Timber | Pine Planks (81) | Bamboo (86) | 58 / 0 / 0 / 0 | 49 / 0 / 0 / 0 |

**Operate the breach.** Open MasonryFireStops paused in Workbench. At tick 144, choose Empty and use Filled Rectangle at x=292–312, y=263–265 to clear the lime-plaster insert in bay 3. Resume and watch the upper oil tray. The paused edit took bay 3 from 63 insert cells to none and did not instantly add upper fire. By tick 256 that bay had 51 upper Fire and 388 upper Smoke cells. The brick insert stayed in place and its upper fire and smoke stayed zero. The two unedited timber inserts both retained all 63 cells in this geometry; that is not a general claim about the materials' fire resistance.

Run make.py to reconstruct each material plane and suite.json. Suite.gd loads the planes into the pinned Workbench, samples the actual material cells, operates the one cut and reloads the fixture. verify.py compares matched headless and graphical receipts and exact whole 512² material-plane resets. The archived verification contains only measurements and frame hashes, not images or private saves.

Application: a closable service chase forces a player to choose when to open a separated space. Compare intentional access, a breach and the unlit control before using the detail in a map.
