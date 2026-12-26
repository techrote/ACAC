# Fuel beds: coal versus charred timber

Compare Coal (27) and Charred Timber (90), with matched unlit pockets, Oil (16) as the positive control and Plain Wall (1) as the negative control. The same open trench and 32 × 12 specimen rectangle are used in each arm. The lit arms start with a 32 × 5 stripe of Fire immediately above the specimen. Replay turns 0, 8, 32 and 96; material counts are for the 215 × 96 view, not mass.

| Lit arm, turn 96 | Specimen cells | Fire | Smoke |
|---|---:|---:|---:|
| Coal | 384 | 198 | 26 |
| Charred Timber | 384 | 161 | 4 |
| Oil | 384 | 248 | 152 |
| Plain Wall | 384 | 160 | 0 |

In the pictures, Coal falls into a low heap even without fire; the lit heap sits under a broader ember plume. Charred Timber keeps its rectangular silhouette and patchy dark grain in both conditions. All eight specimens retain 384 cells in the sampled crop. This is a demonstration of differences in spreading, visible fire and smoke, **not** of fuel consumption, burn-through, or a universal fire-resistance ranking.

Run `python make.py <scratch>` in an empty writable scratch directory. Set `LIVING_ATLAS_ROOT` to that directory and run `Suite.gd` from the pinned Workbench. Run once headless and once with the real Compatibility renderer in separate profiles, using `LIVING_ATLAS_FRAMES=<scratch>/Render` for the graphical pass and the log path `<scratch>/Render/native-render.log`. Then run `python verify.py <scratch>`. The manifests record fixture digests, all 32 frame hashes, exact headless/graphical crop parity and exact whole-512 reset. No raw material plane or image is included.
