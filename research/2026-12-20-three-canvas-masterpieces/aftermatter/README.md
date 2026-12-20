# Aftermatter

Three fresh CyberSand attempts after actual Workbench screenshots exposed overly regular grid textures in two Collision Collage rooms. The final set has no lettering or alphanumeric glyphs in the authored material planes. Workbench's own pilot bubble is UI, not part of the save artwork. The six images below are cropped from real GTX 1650 SUPER Workbench frames; they are not flattened palette approximations.

| Room | Visual decision made from GPU review | Native check |
| --- | --- | --- |
| Amber Mouth | Built a curved ochre shell and a six-part vertical slalom rather than repeating Suture's straight corridor. The first GPU pass made the right cavity too monochrome; two dark crystal facets now give it a focal point without filling the route with marks. | Stock Drifter route and exact reset. Holding right alone fails. Reopened native stages 0/49/194/650 exactly. At tick 650, 3,251 cells differed from start; seeded materials include 50 distinct IDs after brush overlaps. |
| Sediment Vault | Replaced the first pass's near-solid blue plate grid with intentional voids around the decks and the lower catch. Kept the copper-colored rock faces and higher pale cut as a single large highlight. | Exact stock three-gap route: six jumps, finish at tick 575, reset at (69,301). The 32-material mix below the route evolves independently: sampled quartz 129 to 556, aerogel 48 to 609 by native stage 483. |
| Canted Kiln | Removed the dense substrate that rendered as graph paper. The inclined crucible and the two lower bowls keep their cast rims; the central flight strip is actual void rather than a textured dark material. | Native 4LY flight clears the two ports and reaches Recovery at tick 726; exact reset. This mix uses 96 strokes across 24 in-game materials. Aerogel appears during native progression, including 655 cells counted at tick 320. |

## Workbench frames

- **Amber Mouth**: [paused](garden-before.png) · [reopened at tick 194](garden-after.png)
- **Sediment Vault**: [paused](sluice-before.png) · [live tick 485](sluice-after.png)
- **Canted Kiln**: [paused](foundry-before.png) · [live tick 258](foundry-after.png)

The tests separate visual inspection, native stage capture, and stock control replay. They do not attribute individual chemical rules in randomly mixed regions. The existing evaluator is pinned to c641a3b065cbe77e03f87c68db23adf7edd1cb1c. The follow-up launchers can find the already-verified copy on Main or DevRig without installing a duplicate.
