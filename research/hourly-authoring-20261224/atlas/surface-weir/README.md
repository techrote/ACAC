# Surface Weir

A little oil catchment can look safe dry and fail when flooded. This editable 512 x 512 comparison keeps the oil dose, receiver size and placement identical, and changes only the water prefill and Metal crest height.

| Bay, left to right | Crest y | Starting Water cells | Receiver Oil at tick 80 / 144 / 256 |
| --- | ---: | ---: | ---: |
| Low, dry control | 281 | 0 | 0 / 0 / 0 |
| Low, flooded | 281 | 1664 | 24 / 80 / 125 |
| High, dry control | 263 | 0 | 0 / 0 / 0 |
| High, flooded | 263 | 1664 | 0 / 0 / 0 |

Open SurfaceWeir paused, step/play, and watch the four bays. Reload the named start to reset. In the low flooded bay, Oil reaches the downstream tray; 125 of its original 360 Oil cells were across by tick 256. The dry low crest and flooded high crest furnish different controls. All four retained 360 Oil cells at every sample. For level design, this is a useful flood-operated spill detail and a case where a visibly higher lip changes containment. It is not a statement about oil mass, general long-term containment or fire behavior.

Run `python make.py` in a writable copy. The editable two-byte plate reconstructs the standard Workbench start, with no painted labels or private map dependency. Run `Suite.gd` on the pinned Workbench source 047a8d743f8f362712f8b4ebbdf8de6c606a5ba2 with LIVING_ATLAS_ROOT set to the copy, and use LIVING_ATLAS_FRAMES for the native Classic graphical pass. `python verify.py` checks both render-mode receipts, the full material reset and four frame hashes. No device saves or captures need go in Git.
