# Wide City — east service link
1 January 2027. Connect the prior upper access route's proved endpoint near x7811 to the service ramp approach near x7975. The existing upper steel service floor features an isolated 18-cell break at x7864–7881/y324; the lower sump opening at x7815–7846/y365 is separate. Bridge the upper gap with a thin five-cell actual steel deck. Add rear-only bolted end plates, a short diagonal web and handrail, and two effect indicators; none is a gameplay collision body. The new 90-cell Empty→Steel span physically joins the existing floor at both ends, but leaves the separate lower sump open and the intentional west bypass launch aperture, all prior ramps, machinery, and actors intact.

Parent Play ad23c81cb99b844a2e9f959822538ba3d26458805d0b2699e47b1695f4058a7f from east-service-ramp, target b32748ef7910c7c1af4001f20e17317d99864a882ae84f29dd4ccee4cf7f30b9. Same six original actors and 870 setup edit stamps, entire prior 192 rear/effect rectangles retained as exact ordered prefixes; add 19 (211 total). No original material cell changes outside that span. The lower aperture remains empty across all 32 x positions. No structural-strength claim.

## Actual native matched witness
Pinned exact Matterworks Godot 4.7/Rapier2D 0.35.2 Workbench with seven independently checked executable/source hashes. Both arms use actual named save/reopen, retained actors and setup edits, then a witness-only Acrobat #4 spawn at (7811,310). This is not an authored spawn change. Normal held directions, no jump or impulse override.

| Result | Candidate (span) | Unchanged stock |
|---|---:|---:|
| East grounded arrival x>7970 | tick 104; (7970.90,317.01) | tick 116; (7970.66,319.63) |
| West grounded return x<7820 | tick 223; (7818.53,318.71) | tick 236; (7819.00,320.16) |
| Samples grounded on gap, eastbound | 2/2 | 1/2 |
| Samples grounded on gap, westbound | 2/2 | 1/2 |
| Accepted normal action submissions | 585 | 625 |
| Native exit | 0 | 0 |

The stock Acrobat can already carry its momentum across this break; this is an architectural continuity and contact improvement, **not** an invented previously blocked route. The matched stock arm lacks the steel deck and loses support on a sampled tick in each direction; candidate remains supported in every five-tick sample while over the span. In this run the connected out-and-back took 13 fewer simulation ticks (~5.5%). This single matched native witness is not a deterministic timing benchmark, a vehicle proof, or a full-city route.

## Reproduction
Run make.py PRIVATE_PREDECESSOR_FIXTURE (exact candidate.play, candidate-setup.json and candidate-frame.json from east-service-ramp). run.ps1 candidate upper and run.ps1 stock upper each execute the small local native out-and-back against the exact pinned Matterworks runtime. Both should complete, while the matched unchanged arm has unsupported samples over the original gap. verify.py RUNTIME_DIR PREDECESSOR_FIXTURE_DIR checks entire plane bytes, lower sump aperture, setup identities and ordered rear-prefix append, the genuine support contrast and exact prior runtime hashes. Optional run.ps1 candidate upper -Render takes the existing shared GPU lease for one isolated actual rendering capture. Keep original raw maps, profiles, logs, frames private. Publish source generator, authoring delta, executable witness and compact receipt only.

The isolated actual 1440×900 GTX 1650 SUPER OpenGL Compatibility capture at 453% was visually inspected. It shows a continuous upper floor with a distinct short rail and V-shaped darker supporting web at the patched span, the existing cyan ceiling lamp and copper brackets, and the visibly open lower sump at the left. The existing machinery and 870 Play setup edits remain visible/intact. Exact image SHA-256 and dimensions are recorded; the native screenshot stays private. No human play or Vulkan claim.
