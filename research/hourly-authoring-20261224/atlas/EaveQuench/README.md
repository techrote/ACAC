# Eave Quench: water placement under an oil-fed roof fire

Two editable Workbench starts test the same roof and fuel geometry, once with **Oak Timber** and once with **Thatch**. From left to right:

1. **Open and lit:** A starter under the eave lights the oil. Look at how flame appears beyond the middle of the bay.
2. **Partitioned and lit:** A full-height metal separator interrupts both the oil shelf and the space above it. The near side still burns, but the far side stays clear at the sampled ticks.
3. **Prefilled and lit:** Deep water surrounds the same starter and fuel cells without replacing them. The near flame survives briefly and produces steam; the far side stays clear at the sampled ticks.
4. **Open and unlit:** The same roof and oil with no starter. This is the negative control.

| Workbench tick | Open: Fire cells | Deep water: Fire cells | Open: far-side Fire | Deep water: far-side Fire |
|---:|---:|---:|---:|---:|
| 16 | 540 | 353 | 0 | 0 |
| 64 | 730 | 159 | 39 | 0 |
| 144 | 675 | 211 | 44 | 0 |
| 256 | 41 | 0 | 12 | 0 |
| 384 | 44 | 0 | 7 | 0 |

Both roof materials gave the same cell counts in this setup. The open and prefilled roofs each retained 1,450 stock cells at all sampled ticks; the separated bay retained 1,354 because the metal replaced 96 before Play. The complete far eave retained all 312 cells; **this is not a burn-through test**. The dry bay went from 432 occupied Oil cells to 20 by tick 384; the prefilled shelf kept 219. The wet bay still held 118 Steam cells at tick 384. These are sampled material pixels, not fluid mass, combustion rate or a universal extinction threshold.

For design, compare these results with [Fireline](../Fireline/README.md): its small falling water charge did not keep fire out of the far end, whereas this different layout's prefill prevented far-side Fire at every sampled tick and reached zero total Fire by tick 256. The two boards do not isolate water dose from placement or geometry. For the next authored comparison, keep this eave geometry fixed and switch water delivery between fill levels and a released overhead tank.

## Replay and edit

Run `python make.py <scratch>` in a new writable folder. Run `Suite.gd` with the pinned Windows Workbench (source `047a8d743f8f`), using Compatibility for matching captures. Set `LIVING_ATLAS_ROOT=<scratch>` and, for a separate graphical run, `LIVING_ATLAS_FRAMES=<scratch>/Render`; create that folder and write the graphical log there as `native-render.log`. Then run `python verify.py <scratch>`. The suite creates the authored starts **OakEaves** and **ThatchEaves** in the profile. Load one to compare while paused, use Play or Step, and use Load start to reset. To intervene, save a disposable copy and paint Fire near the left edge of the fourth bay's oil (x391–424, y260–274). For a dry-to-wet comparison without changing the roof, edit the third bay's water in a copy before stepping. No binary planes, saved starts or images are included in Git.
