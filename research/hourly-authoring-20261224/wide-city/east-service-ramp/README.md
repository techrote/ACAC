# Wide City: east service ramp
1 January 2027. Extend the prior altitude-bypass route without changing that route. At the extreme east service terrace the existing stair-like machinery platforms descend abruptly, so walking east is easy but walking west returns underneath the original upper floor. The new steel ramp follows the existing grade from x7995,y324 to the lower floor at x8095,y365, retaining every original solid. Only 467 Empty-to-Steel Play cells are added. The intended use is a walkable return connection rather than another jump or a repeat of an earlier traversal.
 
The thin five-cell deck intersects the existing steel stairs where they already support the ramp. Three rear-only steel/structural struts (nine rectangles) extend to the lower floor, with four small effect indicators. These are decorative and do not supply physical support. The width, existing floor stock and overhead machinery remain untouched; original actors and all 870 setup edits are retained, as are the prior 179 rear/effects rectangles in their exact original order. The new 192-rectangle document uses the same presentation.

## Native movement evidence

Same exact previously pinned Matterworks Godot 4.7/Rapier2D 0.35.2 runtime, default Workbench actor action gateway, save/reopen verification before each witness-only spawn at (7975,310). Both arms used ordinary moving right until the lower arrival criterion, then left until upper return, with no jumps. The authored start is not edited.

| Arm | Result |
|---|---|
| New ramp | Lower arrival at t74, x8085.28 y353.97; returns to upper deck t656, x7978.48 y319.95, exit 0. |
| Unchanged altitude-bypass parent | Lower arrival t74, x8085.50 y357.58; walks back beneath the upper deck, ending x7949.10 y359.83, exit 3. |

The ascent is slow in spots on the raster stair profile, but normal uninterrupted held movement completed without any jump. No assertion of vehicle support or structural stress qualification, no complete-city route claim. The upper deck approach and lower structure are unmodified other than exact additive ramp cells. 

## Reproduction
Run make.py on the private exact parent fixture directory containing candidate.play, candidate-setup.json and candidate-frame.json from the east altitude bypass. This checks the parent Play and frame hashes, extent and exact setup identities before producing the candidate and stock arms. Run run.ps1 candidate upper and run.ps1 stock upper using the pinned runtime; the second returns a deliberately failing movement result (native exit 3). Run verify.py RUNTIME_DIR PREDECESSOR_FIXTURE_DIR to validate entire-plane differences, exact setup, prior rear rectangle prefixes, native trace/metadata and all seven runtime hashes. Optional isolated -Render takes the shared GPU lease only during actual capture. Publish only the reproducibility source and compact numerical receipt; never publish private raw maps, full traces, screenshots or logs.
\
Actual isolated 1440x900 DevRig GTX 1650 SUPER OpenGL Compatibility capture at 422% shows the continuous diagonal deck between the upper service floor and lower machinery terrace, with the retained stair shelves and three rear support struts visible beneath it. The original water chamber and marked equipment to the east remain intact. The image was visually inspected and its SHA-256 is in evidence.json; the raw image stays private.
