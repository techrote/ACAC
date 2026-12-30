# Steel Release: use a formed plate as a sacrificial hopper floor

Continuation of Screened Steel (same actual native Coal–Bloom Steel–heat interaction), with a longer catch receiver and separate matched control. Sieve (208) meters 744 Coal (27) from the charge in every bay. The two hot Bloom Steel (268) billets each become 68 Steel Plate (62) cells by t96; the cold one remains Bloom. The formed sheet retains all coal above it.

At **t160**, pause. An ordinary native Workbench cell edit erases 40 cells of the finished left plate and the same central strip of the cold bloom, and opens the identical 40-cell lower drain-floor socket in every bay. Keep the middle finished plate intact as the causal control. The packet is exactly row-major, unique, and the native completion receipt changed 200 cells. An earlier unordered packet was explicitly refused before making changes: the native editor requires exact unique row-major order. No materials are painted into the receiver.

| Bay | Plate after cut | Coal in catch (y>=315), t240 | Coal in catch, t480 | Lava in catch, t480 |
|---|---:|---:|---:|---:|
| Left — hot, cut | 28 Steel Plate | 447 | 479 | 155 |
| Middle — hot, intact | 68 Steel Plate | 0 | 0 | 204 |
| Right — cold, cut bloom / metal jacket | 28 Bloom Steel | 0 | 0 | 0 |

Total observed coal below the sieve stays 744 in each of the three bays throughout t96–480 (including catch); the physical handoff is transport, not additional creation. Both hot jackets drain, but only removal of the already-formed plate permits the coal to pass. The cold metal jacket itself remains a separate solid barrier. The release is manual authoring, not automatic actuation, not a mechanical body, and not extraction of the steel sheet as an object. It establishes a usable native containment/cut/release sequence.

## Reproduce

Run `python make.py` in writable scratch, then `Suite.gd` via retained source-matched CyberSand 99a6e61c project and exact pinned native DLL from verification. Set `LIVING_ATLAS_ROOT` to scratch; set `LIVING_ATLAS_SELECT` empty and `LIVING_ATLAS_FRAMES` empty for headless. Use separate writable profiles. For capture, set frames to the scratch Render dir, select Godot OpenGL Compatibility at 1440x900, log to Render/native-render.log. Use normal headless redirected stdout as Head.out. Run verify.py to compare native results, edit readback and exact whole-512 starting material reset, plus real PNG hashes. Native named editable start is created and read back before run and restored after. No text on authored cells, actors, new engine code, shader, raw capture publication, or catalogue admission. IDs 208 and 268 remain outside the original 197-entry ledger (unchanged).

Next distinct reference: use the physical coal charge delivered to the catch as an input to a different native process (rather than repeating another cut or bloom conversion); alternatively demonstrate true mechanical delivery from a detachable sheet where the native structure model permits it.

