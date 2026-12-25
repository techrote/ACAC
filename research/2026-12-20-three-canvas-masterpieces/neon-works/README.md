# Neon Works: compact cyber supermaterials

Three independently hand-authored 512×512 CyberSand rooms. Each uses one live Play plane and three separate native STRATA décor planes (Background, Scripted, Effects). Retaining a small footprint lets each room put one experiment in the center instead of scattering several across a panorama. The styling borrows from server architecture, industrial tooling and ultraviolet instrumentation, not simply a brightened palette.

| Room | Drafting choice | Entry point |
| --- | --- | --- |
| Packet Cathedral | Sectioned cyan server towers, cable traces, one-way visual wayfinding, and a paired Memory Mesh bench under the route. | [Layout](packet-layout.png) · [Workbench](packet-runtime.png) |
| Chrome Autoclave | Mirrored articulated tool arms frame the repair cell above a pair of real jump gaps. The catcher gives the failed route somewhere to go. | [Layout](autoclave-layout.png) · [Workbench](autoclave-runtime.png) |
| Violet Floodgate | A violet containment arch frames an independent live coolant basin and two signal strips. The quiet catwalk leaves the mechanism readable. | [Layout](floodgate-layout.png) · [Workbench](floodgate-runtime.png) |

## Native observations

**Packet Cathedral.** The first route ran into a real intake rail at x141 instead of descending. The successful route goes around the western end, passes five waypoints in 921 route ticks, and arrives at (397.92, 233.24); the D-only control blocks near x166, and Restore returns to (104, 253). Simulation and Rapier ticks agree (946 each for the tested route session). Authored labels and light traces are not signal evidence. The exact saved material plane, replayed directly in the native world with stock parameters, latched 78/78 powered Memory Mesh cells and 0/78 inert cells; the signal first reached the far endpoint at tick 77. The recorded/active signal bits are not saved by material-only Flatten.

**Chrome Autoclave.** Three fed repair sites go from Gel to Scar by native tick 32; the unfed fourth stays Gel through tick 240. Ordinary key events clear the two jumps (middle x236.59 at tick 175, far deck x373.91 at tick 329); D-only drops to the catch floor. Repeated normal Play/Pause/Flatten at ticks 0, 41, 142 and 303 preserves all décor and exact saved materials on reopening. [Repair start](autoclave-repair-before.png) → [repair at tick 142](autoclave-repair-after.png).

**Violet Floodgate.** Normal Play/Pause/Flatten at ticks 0, 40, 141 and 302 preserves the exact reopened material plane and décor. The right chamber has 0, 0, 173 and 504 Water-ID cells respectively; no Water-ID cells are outside the sealed chamber in those snapshots. These counts are occupied pixels, not conserved volume. The signal strips do not operate the coolant throat. [Initial charge](floodgate-coolant-before.png) → [after settling across the throat](floodgate-coolant-after.png). The Acrobat crossed the catwalk to the 16-cell observation marker (408.73, 381.71), then reset exactly to (77, 374). The passing replay used the built-in stock right-input tape with 280 accepted actions and native/Rapier ticks 309/309; synthetic key events stalled near spawn. The initial tape refusal was a missing engine-lab launch flag, not a geometry result.

## What to keep and what to improve

- The Autoclave is the strongest in composition: the tool arms make the central repair cell read before the signage does. Two small deck gaps turn the one-room layout into a route without stealing the focus.
- Packet Cathedral has the strongest environment storytelling. The dense tracks and repeated tower faces establish scale, although the west-route marker is less obvious than the deceptive direct descent. The launcher guide gives the tested detour.
- Violet Floodgate has the clearest material change at room scale; the upper dark arc gives bright coolant an uncluttered anchor. An actual moving shutter would be a separate mechanic, not something this build pretends to simulate.
- Compare authored arrangements with GPU captures rather than treating them as interchangeable. The game applies its own brighter line rendering; Play alone loses significant structure in every room. The crops contain no Workbench UI chrome.
- The before/after crops are direct material-ID renderings from native Play snapshots, not GPU screenshots or a record of hidden state. Restore the fresh room to repeat signal phase.

## Release checks

The extracted launch pack used Godot 4.7 / Rapier 0.35.2 on the GTX 1650 Super and the pinned evaluator `c641a3b065cbe77e03f87c68db23adf7edd1cb1c`. All three ordinary named loads and resaves preserved the native material and STRATA document exactly, and toggling each of the three décor planes independently changed the graphical output. The ZIP contains only the authored saves, previews and launchers; no engine copy, work profiles or raw local logs.
