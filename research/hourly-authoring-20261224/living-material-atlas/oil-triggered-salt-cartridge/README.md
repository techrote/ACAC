# Oil-triggered Salt Cartridge — autonomous sluice, separate output signal and reactive payload

**Native Workbench material reference, stock engine only.** This continues the SwellClay Auto Sluice with a consequential second action instead of another independent sample. The actual delivered Oil, not a scripted pulse or upstream signal, drives a separate OilFloat sensor circuit. It opens an isolated native TripBolt salt cartridge: the falling AlloyFilings release the Salt into a separate Water basin and actual Brine forms. No timed paint, manual release, injected state, actor/rigid-body command or new native code.

Pinned source 99a6e61cbfdb48e1791b1c85b5880beddc2a4b4b and Windows DLL SHA-256 2ec0125d1b861655e391c9e75f7edeebac981959dd9e56a5ebb9123f2e6d0447, Water Wave Flow (FreeMass carrier). At authoring, current CyberSand main 2637f3f918acc20fa4a2419dce1502eefa1b90ab has identical exact Git blobs for the relevant expansion kernel, compound kernel, interaction table and catalogue; the tested DLL nevertheless remains the explicitly pinned earlier evaluator, not a claim of testing the newer Vulkan product.

## Geometry and causality

Three sealed comparative bays use the single-feed Auto Sluice: 25 SwellClay 233, one actual Water cell at the drain, actual FloatSwitch 251 and two DelayCell 222 branches, one drain and twelve catch DropGlass 300 gates, separating partitions and dry conducting shafts. Each contains 280 finite Oil cells; all three now have Wet input. The rightmost arm is not a dry bypass: it repeats the working upstream sluice but breaks only the independent secondary circuit.

The downstream sensor strip is twenty OilFloat 286 cells in the receiver floor. Its Synaptech 146 wiring runs under those sensors, around the right outer wall and into a physically isolated elevated cartridge. There is a three-cell insulating separation from the upstream support wire, and no oil/water contact between the main receiver and the elevated Water basin. A single TripBolt 253 holds nine Salt 23 cells above 56 authored Water cells. Its signal path reaches the bolt from its side, not from the falling Salt. Native source in world_compound_kernels.inc implements OilFloat as a contact sensor (near Oil, state A 255); native world_expansion_kernels.inc implements TripBolt as a finite signal-triggered release clock, replacing itself with tagged falling AlloyFilings 235. The stock interaction table contains Water plus Salt -> Brine 24 plus Brine, probability 255. These are fictional engine material rules, not real chemical process instructions.

Controls:
- Left: both material circuits intact.
- Middle: two-cell breaks in each upstream DelayCell branch. The wet SwellClay stays obstructing the aperture, the downstream OilFloat receives no Oil and the secondary cartridge remains closed.
- Right: both upstream branches intact; two Metal cells interrupt only the independent output wire on the right wall. Oil really reaches and touches its sensor strip as in the left arm, but the secondary gate does not fire.

## Full native Workbench sequence

At t48 the wet throats have 44/46/48 SwollenClay cells in total, including 19/21/23 obstructing the actual passage. The differing positions and initial Oil motion yield small differences; the control does not rely on all native outcomes being spatially identical. At t512 the intact drain gates have converted, by t1024 all 12 catch gates have converted in both left and right arms while the middle remains closed.

| Native tick | Receiver Oil left/mid/right | Oil at sensor row left/mid/right | Secondary TripBolt left/mid/right | Secondary Brine left/mid/right |
|---|---|---|---|---|
| 0 | 0/0/0 | 0/0/0 | 1/1/1 | 0/0/0 |
| 2200 | 0/0/0 | 0/0/0 | 1/1/1 | 0/0/0 |
| 2400 | 0/0/0 | 0/0/0 | 1/1/1 | 0/0/0 |
| 2500 | 7/0/1 | 6/0/1 | 1/1/1 | 0/0/0 |
| 2600 | 12/0/10 | 12/0/10 | 0/1/1 | 18/0/0 |
| 2700 | 15/0/14 | 15/0/14 | 0/1/1 | 18/0/0 |
| 2800 | 15/0/16 | 15/0/16 | 0/1/1 | 18/0/0 |
| 3400 | 15/0/16 | 15/0/16 | 0/1/1 | 18/0/0 |
| 5000 | 15/0/14 | 15/0/14 | 0/1/1 | 18/0/0 |

At t2600 both upstream-intact apertures contain neither loose nor solid clay; the left gate has genuinely become one AlloyFilings in its cartridge, all 9 Salt are consumed and 18 occupied Brine cells appear. The right gate has exactly one TripBolt, all 9 Salt and zero Brine despite actual sensor contact. The Wet upstream-broken middle remains physically closed. By t5000 the left/right throats have all 97 sites Empty, middle has 21 solid clay and 56 Empty sites; 43/45 dried loose clay are retained in isolated catch shafts, no Water there, and all 280 Oil cells per bay are accounted at every sample. Each intact upstream circuit has 13 Cullet; middle zero. The secondary basin began with 56 occupied Water, redistributed to 64 around t256, and final left/mid/right counts are 61/64/64 Water. These are occupied cell counts, not a liquid mass ledger. The native pair reaction consumes a Salt pixel and one Water pixel to make two Brine pixels, but fractional Wave Flow and re-leveling mean the displayed Water occupancy cannot be treated as a stoichiometric mass measurement.

## Separate exact stored-state witness

A direct native diagnostic on the entire authored full-chain plane did not reproduce its Workbench signal timing/configuration, so it is not used as a substitute for the full Workbench proof. The deliberately isolated receiver-only diagnostic reproduces the exact secondary geometry and same two-cell output break, but removes upstream Oil and authors a finite 15 Oil cells directly on the existing receiver floor in left and right arms. Middle has no Oil contact. It uses an independent direct native World, unchanged stock bridge inspect_cell for stored material and state bytes, and no in-run edits.

Actual native tuples are reported as (material ID, state A, state B), not inferred from glow. At tick 0 live sensor counts are zero despite the authored Oil contact. At tick 1, 16/0/16 OilFloat cells have A >= 240. At tick 16 the lower wire samples A=3/0/4; at tick 32 upper wire samples A=4/0/0. The lower wire in the broken arm genuinely fires, but the upper wire and cartridge-side sample remain zero through every sampled tick. At tick 48 the complete TripBolt is (253,12,255) while both controls are (253,0,0); at tick 64 it is (253,4,255). A falling Salt 23 occupies its former gate position at tick 80 and the site is Empty 0 at tick 96. Both controls remain untouched. This is direct state evidence of the same receiver circuit in isolation, **not** a claim that those local tick numbers are the same as the Workbench chain's later trigger. The Workbench captured actual Oil sensor adjacency and the matched material outcomes over 5000 native ticks; the independent receiver witness proves the signal and release clock mechanically.

## Authoring value and limitations

This is a one-shot autonomous sensor->signal->reactive payload stage. Use its isolated output wire pattern to relay physical arrival events into consequential separate rooms, and use actual broken-output control rather than counting a visible glowing wire as proof. The throughput is small (15/14 received Oil) but sufficient to fire the downstream cartridge without a manufactured sensor trigger. The upper salt cartridge is deliberately isolated from the main receiver; this is not an oil/brine reaction. No claim about continuous self-reset, pressure seal, all Water solvers, structural strength or broad renderer/actor performance. It is an editable native material reference.

## Reproduction

Run make.py to generate OilTriggeredSalt.play and suite.json. Launch Suite.gd on the isolated pinned Workbench with LIVING_ATLAS_ROOT pointing to the fixture directory and LIVING_ATLAS_FRAMES unset for headless or pointing to a separate frame directory for actual Compatibility capture. The ordinary named-save loader and native step API are used; no command/edit receipts. Use make_probe.py to author the separate OilFloatLocalProbe.play; launch LocalProbe.gd in the pinned native project with user arguments after --: plane path, its SHA-256, and output probe_local.json. The direct diagnostic uses only the stock World API. The verifier accepts fixture root and output JSON path, checks native sample material counts, exact source/whole-world reset, exact stored tuples and actual graphical crop parity when present. Actual GTX1650S Compatibility render and isolated headless agree exactly across all sixteen complete material-crop samples, native counts, no-edit receipts and whole-world named-save reset. Seven actual frames captured; visually inspected t2600 and t5000: left cartridge visibly emptied and upper wire pulses, right lower sensor wiring pulses but broken upper circuit retains Salt, middle remains blocked. No Vulkan or human-play claim. No raw native capture, save or private paths belong in source publication.

For manual use, copy the provided CYSFLAT named start (extension .json) into an isolated Workbench profile's workbench directory, load OilTriggeredSalt and unpause. No edits are required. The second action completes near t2600 (about 43 simulated seconds at 60 ticks/s). All three basins remain comparable in one canvas.
