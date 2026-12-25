# Three playable CyberSand canvases: stage record

Work in progress. Art evidence is not proof of playable delivery; the actual saves and evaluator stay private.

| Scene | Foundation | Current evidence |
| --- | --- | --- |
| Gremlin Lift Workshop | Exact material-plane copy of Astra turn 44 (1024×1024) | [Unmodified baseline](workshop-00-astra-baseline.png). Composition review: preserve the lower-right gremlin, conveyor, and right-wall valve; prototype a narrow maintenance ascent through the empty bay between them. No motion test yet. |
| Flooded Raptor Railyard | Original native GEN layout | Native layout selected; see below. |
| Gargoyle Cloister | Different original native GEN layout | Native layout selected; see below. |

## Stage 00: workshop input custody

On 20 December 2026, the aligned original plane and canvas-only PNG were copied without any conversion or repainting. The original is untouched. These are separate SHA-256 digests: material plane 5089bf30c71447c3f9027563e3b92d685e034f24e31f1902f065b9926bf29ce0; stage render d1ff0230540c6d7783c8b7676172302094b266289a22244dcb6c04e16f773f95. The render is native-size and uncropped. It records the composition, not a native-save round-trip or any verified traversal.

## Stage 01: workshop rough route

[Full-canvas draft](workshop-01-maintenance-ascent.png), SHA-256 347b278f28a3d534043e3e0599765490012ae8ca7ba403916874d43461e4a1ae. An isolated native material edit changes 2,191 cells: an entry pad, aligned openings through four floor bands, staggered maintenance treads, and start/goal markers. The original gremlin, conveyor, and valve pixel regions remain unchanged. The art is deliberately spare here so geometry and readability can be checked before decoration.

Native proof now recorded for the **unmodified baseline**: the ordinary Workbench named load and re-save reproduced all 1,048,576 material cells (64 capture tiles; converted 16-bit plane SHA-256 6481addaf52c3d3bbbbdbf533f5944dabdc1cf3487185ecad03002a299ffe48a), then a native step settled with no backend refusal. This is not yet actor traversal proof for the rough route. Check treads under normal controls before committing to an acrobat or a flight route.

## Stage 00: two original native GEN layouts

The in-game architectural generator produced four separately seeded 1024×1024 candidates from advanced GEN Zone Types. Each generated packet passed the built-in attestation; native capture after installation matched every packet cell. These are independent sources, not Astra copies.

- Railyard: [Megatruss Station](railyard-00-megatruss-station.png), preset index 85 (zero-based), seed 202612201, material SHA-256 8f5b24e372e626f5563f9d251f507612521fc277c0536f6c6f3c451777660260. The long rusty spans and open service bay read as rail infrastructure. Interlaced Viaduct was generated as an alternate.
- Cloister: [Cathedral Megaframe](cloister-00-cathedral-megaframe.png), preset index 86, seed 202612203, material SHA-256 cb5d272b14fe3514d752d78bf49d4323766e8a0bd828ab9c1e4a8c5b41c148d8. Tall cream and brass vaults make a distinct silhouette and give a protected place to stage a small gargoyle. Rosework Gatehouse was generated as an alternate.

## Stage 01: railyard rough route

[Full-canvas draft](railyard-01-truss-crossing.png). Local dry grating crosses a shallow pocket of water while respecting the rest of the station. Two route markers bookend the short crossing. Three raptor silhouettes were extracted with the native art-plan interpreter from the earlier SubQ railyard study, then set into a sealed relief below the crossing. A few source colors were deliberately translated to sturdier material IDs; the study's fully filled background was not transplanted. Material-plane clearance was checked; actor traversal and water containment during play were not yet verified.

## Stage 01: cloister rough route

[Full-canvas draft](cloister-01-roost-passage.png). A 300-pixel low passage links adjacent bays. The edit bridges 29 floor cells and sets a verified native gargoyle stamp near the destination. Its silhouette is intact; loose stamp materials were repacked as reinforced concrete and basalt for stability. Static clearance passed at all six waypoints. It is not yet a verified live walk. Keep upper vaults open and use restrained light accents so the gargoyle reads against the brighter arches.

Both selected unpainted GEN saves also reopened in independent fresh Workbench processes through ordinary Load start and GEN Verify/Install. The installed material planes and all PNG bytes matched both original renders exactly. Unpainted foundation tests are not tests of the edited routes.

## Stage 01 native gate

All three drafted Workbench saves now pass normal named load, exact full native material parity, normal re-save with the same material digest, actor spawn at the authored location, and a settled native simulation step. The art did not change, so these checks reuse the three Stage 01 renders above. In the exact workshop draft a fresh isolated pilot test also advanced both simulation clocks, moved the ship under normal inputs, froze while paused and restored the exact spawn. A sustained-thrust route attempt reached only y=952 of the y=808 target; the workshop ascent needs a better flight lane or guided piloting. None of these checks substitutes for a visible start-to-goal playthrough.

## Stage 01 motion tests: what the save gate missed

The independent headless tests entered the standard pilot route and submitted ordinary movement actions. The workshop ship responded, but sustained thrust drifted into the stepped section and failed to reach its goal. Rail repeated its result at two input efforts: Acrobat jumped about 8.5 cells but did not move forward in either attempt. Cloister's Acrobat also stayed close to spawn despite advancing both simulation clocks and accepting movement actions. These outcomes do not identify a bad map floor or controller bug by themselves. The next pass starts with a separate flat calibration before changing either horizontal layout. No render changed during these tests.

## Stage 02: taller lift, clearer signals, quieter cloister

| Scene | Render | What changed |
| --- | --- | --- |
| Gremlin Lift Workshop | [Stable open lift](workshop-02c-open-lift.png) | The stepped treads became an 82-pixel-wide flight shaft. Paired guide rails and a side console explain the space without blocking it. A first draft painted new accents in the powder Rust; it was superseded by stable Rusted Steel. The original gremlin, conveyor and valve rectangles are unchanged. Material SHA-256 2e72c5f73e502d6854aab08622fc8cac56bfc5fc734527805b6ca81198cc36de. |
| Flooded Raptor Railyard | [Signal cabinets](railyard-02-signal-cabinets.png) | Amber parcel-side and cyan exit cabinets, darker framed relief and stable steel in place of 25 loose Stone pixels. All 721 original basin water cells and the guarded overhead area are unchanged. This verifies authored geometry, not water retention after running. Material SHA-256 dff192f63adc7c84f94241c62fc2f2162fd966717370d6558b30208d12bef2f0. |
| Gargoyle Cloister | [Verdigris roost](cloister-02-verdigris-roost.png) | Three leaded insets, dark mortar, path stitching and a single bright eye on the guardian. All 2,362 changed cells were already solid. The occupancy and hard-material masks remained unchanged, so the finish does not narrow the route. Material SHA-256 54dc45ad54f37b434a0f0a09e7fa3f675bbb9990928233cde14768d361182ec1. |

Independent composition review favored the cloister's glass and eye as a single focal group rather than repeating them across every vault. The railyard's water looks like a stripe in the still, and the broken trusses and relief give it most of its visual identity. All renders are full 1024×1024 native-size canvases; these are polish checkpoints, not final playthrough results.

The [intermediate workshop variant](workshop-02-open-lift.png) was rejected after a complete palette diff found 355 newly painted powder-Rust cells still present in the compressor. The latest variant has no added Rust powder anywhere; exact inherited material behavior is unchanged outside the edits.

### Stage 02 runtime follow-up

All three selected Stage 02 saves reproduced the full native material plane after ordinary named load, re-saved without mismatch, spawned their intended actor, and took a healthy native step. This reused the same renders above. The isolated launcher also prepared a fresh, checksum-verified profile for each map; visible launching has not yet been tested.

- **Workshop:** Vector Rush reached the shaft's marked goal box under continuous ordinary upward input, at (846, 818.20) on actor tick 120. Starting pose restored exactly. This proves ascent into the box, not a stop or dock at the console.
- **Cloister:** The normal controller's input tape brought the Acrobat from (417, 557) to (678.72, 566.52), entering the marked goal radius by actor tick 251. Pause and restore worked. The art and walk route stayed unchanged.
- **Railyard:** All 721 basin cells, the surveyed bridge region, and both relief captures were unchanged after 121 native simulation ticks. The Acrobat moved under the same normal input path but stopped at x480.3, short of the target at x631. The next revision repairs the raised western approach rather than replacing the actor or erasing the basin.

The earlier no-motion reports on the two ground routes were confounded by the headless input harness. On an unchanged flat calibration, the built-in tape through the normal Workbench action path moved the Acrobat about 100 cells, versus less than one with the earlier method. Full visible player input and ergonomics are still a separate gate.

## Stage 03: railyard level approach

[Full-canvas draft](railyard-03-level-deck.png). The 427-cell edit extends the dry deck to the entry and exit, so the raised western ramp is now only an abutment below the walking surface. The start and marker centerline move up to y497; the basin and relief stay byte-identical before simulation. Material SHA-256 974be5a8b71c168101456b3c5acab170ea03f69398824842afb251885106179c. The unchanged Stage 02 layout with a stock 4LY Trainer also reached a nearby air-route target in a separate trial. Keep it as a fallback without replacing the intended Acrobat route until the level deck is tested.

The level-deck version subsequently passed ordinary named load, exact native material re-save and the live route test. Holding D after settle, the Acrobat entered the goal radius at (617.48, 503.53) at native/Rapier tick 174, then paused and restored to (450,497). This selects the intended grounded route for the next visible playtest. The level-deck render above is unchanged.

### Stage 03 basin qualification

An independent 121-tick run loaded the exact level-deck save. The surveyed region contained all 721 basin water cells after the run, and no water was observed outside the basin within that region. The complete surveyed region and both sampled raptor relief patches matched their pre-run material digests. This confirms that extending the deck did not strand, drain or replace the authored water in this test. The Stage 03 render above is unchanged.

For controls, **Afterimage** is the display name of the Acrobat model used on both ground routes. Its D action moves right under ordinary pilot controls. The three marked destinations are visual landmarks, not scripted objectives.

## Stage 04: workshop beacon and graphical commissioning

[Full-canvas Workshop render](workshop-04-destination-beacon.png). The upper lift now has an asymmetric amber and cyan beacon made by recolouring 196 existing hard jamb pixels. The full flight shaft, the occupied cells inherited from the Astra parent, and the nominal spawn were unchanged. The native material digest is 30a722d2a0f3f5d2ca6975fcbec39b3a16ae2d0491237ece78a3f33b3f2642b8. The new start passed full native material capture, ordinary re-save, a native step and a repeat of the headless ascent into the target box.

All three selected starts then opened through the normal **Paint & save → Load start** route in an isolated graphical Windows Workbench on GTX 1650 Super. The saved actor was already the selected pilot on each load. **View → Follow selected** framed the Workshop shaft and Railyard crossing; a zoom-out step in the Cloister framed both the spawn and the guardian. There are no new screenshots here for the unchanged Railyard or Cloister art: the commissioning used the same renders and exact saved material planes as above. This was a visible load, camera and live-simulation check, not a full visible keyboard playthrough: the remote desktop can send taps but cannot hold a Windows key. Sustained-route evidence remains the separately labelled native/Rapier tests.

### Final route and handoff checks

The exact Beacon save also passed a slower Workshop route. After 30 settling ticks, a held-up input for 74 ticks followed by neutral coast brought Vector Rush to within 0.03 material cell of the marked point. The craft stayed upright and returned to the exact spawn on Restore start. This is a reach-and-coast maneuver, not a landing or physical docking event.

The private package contains the three verified native starts, original-size/art-detail previews and Windows launch wrappers; no evaluator binary is duplicated here or in the package. All 16 archive entries extracted byte-identically. All three launch wrappers staged their named saves and validated checksums from a fresh path with spaces in Windows PowerShell 5.1. Sustained actor input is a separate automated native check for each route; none of the markers implies a scripted win condition.

## Reforged: playable routes over straight-line demos

The first release proved the canvases loaded and could be traversed, but asked little of the player. It remains a historical baseline, not the final design. The rework keeps the previous starts separate, uses native material art, and makes landmarks do double duty as route signals.

| Canvas | Iteration and design | Native runtime evidence |
| --- | --- | --- |
| [Gremlin Lift Workshop](workshop-05-route.png) | A cross-section of a heat exchanger built into the original Astra structure. Panels signal an amber launch, overhead cross, and cyan docking bay. The central turbine is both the visual focus and the barrier that separates the ascent from the descent. [Full stage 05](workshop-05-gremlin-lift.png). | The normal Workbench keyboard sampler received simulated key edges. The lander passed both approach gates, then held the arrival area for 18 physics ticks below 13 cells/s. Restore returned the exact launch position. |
| [Raptor Cut](railyard-05-route.png) | The Megatruss parent gets its own flood-control district: water-filled floor, pump cabinets, native raptor reliefs, staggered numbered baffles and a cyan control berth. [Full stage 05](railyard-05-raptor-cut.png). | Six stock-WASD maneuver legs took 1,742 simulated ticks; the craft stopped near the berth. The D-only control hit the first baffle. Art remained exact in a 120-tick live check while the flood settled inside the observed basin; occupied cell counts are not mass. |
| [Gargoyle Cloister](cloister-06-route.png) | The rose window and redraw of the shrine guardian establish the focal point. The [stage 05 blockout](cloister-05-guardian-blockout.png) mistakenly put a sign in the movement path; [stage 06](cloister-06-spillway-and-shrine.png) makes the arrows floor inlays. | Plain walking stalled at the spillway. Two timed jumps and ordinary movement reached the shrine at tick 259, and Restore returned the exact start. The optional upper ledge was not qualified. |

All three launchers were tested on the pinned Windows evaluator: native named-load, pilot selection and initial framing, with a separate captured NVIDIA compatibility render of each route. The full traversal tests were automated in the actual native simulator, not human playthroughs. The marked finishes are not scripted victory screens. Public material here is limited to authored renders and this process record; playable saves are delivered privately.

[Reforged Expedition: expanded routes and the three tunnel-cut-free GEN bases](expedition/README.md).
