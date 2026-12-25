# Breakpoint Trilogy: destruction at room scale

Three distinct CyberSand concept rooms, all using ordinary named Workbench saves and stock fictional material behavior. These designs pursue a conspicuous change in silhouette rather than another tiny readout: the left rack of a twin vault gets eaten, a latch fails and spills the upper exchange reservoir, and one of two matched glass frameworks dissolves from the top toward its catch.

![Before and after comparison](comparison.png)

| Room | Live mechanism | Witness and controls |
| --- | --- | --- |
| **The Eater Vault** | Finite Grey Goo removes parts of an armed timber lattice, produces mobile waste, and expires. | At ticks 0/21/121/361, the armed chamber’s Wood counts were 10,532/9,352/8,859/8,859. By tick 361, 3,413 cells changed, Waste reached 1,925 and no live Grey Goo remained. The other chamber and the exterior were byte-identical. |
| **The Drowned Exchange** | A sacrificial material latch fails under stock simulation, the elevated reservoir drains into the receiver, and the arriving mix precipitates around Quartz seeds. | In regular Workbench the latch dropped from 20 to 6 Wood cells by tick 903. Some 300 solution cells had arrived before any net crystal growth at tick 602; by tick 903 the receiver held 1,973 solution and 1,173 Quartz (1,166 new). Removing only the fire in the matched isolated native fixture kept all 20 Wood cells, no receiver flow and the original seven seeds at tick 800. |
| **Faultglass Foundry** | A falling fictional etchant destroys a glass frame and collects at the base after gaps open. | The exact Workbench stages at ticks 0/65/322/1091 went from 7,301 Glass cells to 6,379/938/244 in the exposed lattice: 96.7% loss. The dry reference stayed at 7,301. The bottom catch recorded 1,588 etchant cells at the last sample; the dry catch and exterior remained empty of etchant. |

## Design review

- **Eater Vault:** a mirrored control is visible at the same zoom and time as the failure. The containment line is physical; the ornamental enclosure and lower flight deck also help distinguish the sample from the pilot's route.
- **Drowned Exchange:** the strongest large-scale reveal: a static top store becomes a falling plume, then a crystal bed. Pilot observation remains independent of the automatic trigger. A thick latch was discarded after failing to open; an alternate etchant route interfered with the Quartz seed.
- **Faultglass Foundry:** a loss of lattice silhouette is more readable than a few dozen damaged pixels in a thick fire test. The earlier flame tests are not presented as a successful large structural failure. The surviving twin shows which material would have remained without contact.

## What “live” means here

The verified after images were rendered from native material snapshots, not painted over the originals. Static STRATA backdrop and props remain decorative and do not supply hidden supports or modify destruction. These are material-grid interactions, not a claim of rigid-body shard physics. The native snapshot/reopen preserves material IDs; it does not serialize hidden ages, actor motion or liquid fractions.

**Reproduction:** Extract the Windows ZIP, open Start Here.html, select the room’s launcher, focus Workbench and press P. Restore start to watch the full event again. Quantitative receipts are tied to the final map saves. Checks used the pinned c641a3b evaluator, Godot 4.7, and Rapier 0.35.2. All twelve ordinary Play/Pause/Flatten checkpoints reopened exactly with all authored planes. Drifter and Acrobat observation routes were replayed on the exact saves. The Eater and Foundry straight-input controls failed as intended without leaving the sandbox.

### Stage and shader evidence

- **Eater:** [start](eater-start.png), [tick 21](eater-mid-one.png), [tick 121](eater-mid-two.png), [tick 361](eater-end.png), [actual GPU at tick 362](eater-workbench.png).
- **Drowned:** [start](drowned-start.png), [tick 301](drowned-mid-one.png), [tick 602](drowned-mid-two.png), [tick 903](drowned-end.png), [actual GPU at tick 822](drowned-workbench.png).
- **Foundry:** [start](foundry-start.png), [tick 65](foundry-mid-one.png), [tick 322](foundry-mid-two.png), [tick 1091](foundry-end.png), [actual GPU at tick 772](foundry-workbench.png).
