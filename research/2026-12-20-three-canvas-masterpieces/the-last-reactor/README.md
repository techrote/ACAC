# The Last Reactor

One hand-built 512×512 CyberSand room: an asymmetric black-steel reactor hall, a short Drifter gallery and three material chains in the same stock simulation. Unpause from the fresh start; there is no script firing timed events or converting cells. The three physically independent stations share the room and run together; no claim that one station electromechanically actuates another.

![Exact material timeline](timeline.png)

## Why the events happen

| Chain | Exact combined-room witness | Matched cut |
| --- | --- | --- |
| **Weave** | Pulse Cell excites the 24-cell Memory Mesh. Its recorded tail releases the Edge Weaver along the steel seam. A separate Nano Feed pellet is consumed at the Nutrient Vein; its remote contribution pays for the last 32 cells. By native tick 400 the seam is 128 Scar Tissue cells long. | Remove the pulse: tail never latches, 0 scars. Remove the single feed pellet: tail still latches, construction stops at 96. |
| **Cure** | In a constrained cartridge the Water-contact foam cell ages to Aerogel at tick 24. The neighboring Oil is consumed as Resin appears at tick 27; Cured Resin follows at 155. Four wet cartridges cured by tick 400. The lower rack also contains falling droplets and visibly shows where the wet front is; do not infer a cure-speed claim from unconfined daughter cells. | Keep cartridge geometry and replace the Water contacts with inert SteelPlate occupying the same four cells: the tracked bead reaches Aerogel at 96, Resin at 99 and cure at 227. Removing Oil in the isolated control strands it at Aerogel. |
| **Cast** | An initially open four-cell throat lets 840 cells of Crystal Solution run downhill into a receiver. It receives fluid before the seeded Quartz front grows. By tick 400 the receiver has 278 Quartz and 187 remaining solution cells. | Block the aperture: receiver fluid stays 0 and the seed stays 1 Quartz. Remove just the seed: 469 solution cells reach the receiver at tick 400 and there is no Quartz. |

Ablations start from the exact final Play material plane and replace only the stated inputs before booting the same native diagnostic. They are scratch clones; the shipped named save is untouched. The direct diagnostic and ordinary Workbench Play/Pause/Flatten captures are separate witnesses.

## Design and assessment

- **Composition:** drawn as one machine, with a weaving rail overhead and two manufacturing stations below it. The bay behind the rail is intentionally dark; the Drifter route sits below the focal line rather than cutting across the equipment.
- **Detail:** the first cast enclosure was an unbroken rock rectangle. The final version projects bevels, inset service panels and small indicator marks as static STRATA effects only onto its existing wall mask. The complete Play plane hash is unchanged versus that earlier pass.
- **Readability:** WEAVE, CURE and CAST are marked in the room. The tiny curing contacts reward zooming in; the large quartz filling the caster is the change most visible at normal zoom.
- **Evidence:** [initial layout](layout.png), [initial Workbench GPU frame](workbench.png), [start](phase-0.png), [first growth](phase-1.png), [middle stage](phase-2.png), [settled](phase-3.png). The stage art is composited from actual stored Material IDs and static décor, not shader screenshots. Flatten does not serialize hidden latch/charge, actor motion or sub-cell liquid state.

The packaged map uses Godot 4.7 / Rapier 0.35.2 in the pinned Windows evaluator `c641a3b065cbe77e03f87c68db23adf7edd1cb1c`. The named file reopened and resaved exactly with three independent native décor planes. The final Play/Pause/Flatten stages preserve the authored hierarchy and reopen with exact material IDs. Native stage ticks: 0, 62, 161 and 642. Room-wide Quartz rises 1 → 7 → 79 → 390 with Quartz plus solution fixed at 841 through those captures. Scar Tissue rises 0 → 11 → 48 → 128. The four-stage run ends with 15 cured resin cells and one oil-less Aerogel control. The GPU smoke ran on a GTX 1650 Super; every decor toggle changed pixels. The exact saved Drifter route passed all four landmarks in 626 route ticks (651 native and 651 Rapier ticks for that session). A D-only replay stopped at the partition and Restore returned exactly to (104,342).
