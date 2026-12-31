# Spore Nursery - substrate-dependent fictional colony

A minimal, unlettered CyberSand Workbench interaction specimen using existing native fictional material IDs Living Spore (156), Mycelium (155), Wood (7), Plain Wall (1), and Nano Waste (140). The pinned gameplay kernel permits Living Spore to settle on specific substrate neighbours; timber selects the Mycelium genotype. Once established, Mycelium's finite local growth budget permits lateral strands and fruit-cap morphology. These are game mechanics, not biological cultivation, real material chemistry or instructions for any real-world process.

## Matched recipe and result

Generate three 512 x 512, schema-2 named starts. Each has a bounded chamber, an 82 x 3 bed at y146, two inert side shoulders and an empty lower catch. The positive and inert arms each release ten single-pixel Living Spore seeds spaced seven cells apart at y128; only bed material changes between them. The empty-timber control has the same timber bed without seeds. No Mycelium is painted at any point. The native script uses ordinary named flattened Workbench load and Step, samples the full live material-ID plane at 0,16,64,192,512, and reloads each named start with exact full-plane comparison. Four genuine graphical viewport images per arm were produced and reviewed privately.

| Fixture | t0 | t16 | t64 | t192 | t512 |
|---|---|---|---|---|---|
| Timber + spores | 10 Spore | 10 Spore | 126 Mycelium | 130 Mycelium | 130 Mycelium |
| Inert Wall + spores | 10 Spore | 10 Spore | 10 Spore | 10 Spore | 10 Nano Waste |
| Timber without spores | bare | bare | bare | bare | bare |

The positive grows entirely above the bed, timber remains 246 occupied cells in all five samples, and the full material-ID digest is identical at t192 and t512. The matched inert ledge accepts falling spores, but creates zero Mycelium throughout; all ten spores expire into Nano Waste by t512. The no-spore control's full material-ID digest never changes. No other living IDs, Mycelium below the bed, or Living Spore below the bed were observed; no daughter Living Spore was separately observed at the chosen sample ticks. The native frames show ten suspended pink pixels at start, a continuous violet strand with four raised cap-like features after growth, inert individual pink pixels at t64 and t192, dark residual pixels after expiry, and a bare timber ledge in the no-spore control. This is a finite substrate-dependent material chain, not proof of arbitrary growth, reproduction, unsupported spans, ecological persistence, or a fully functioning production map. Do not claim a daughter-spore chain from these measurements alone.

## Reproduce

Use a separate pinned private CyberSand source `8d24de345fb70859bb09fbfa2bc53853f54634f4`, Godot 4.7, matching Rapier, and committed Windows native extension SHA-256 `4986bf6b1e39ce3829abd5a332409b93e9ead01b908b827555cda9bce8dc6496`. Use an isolated profile and supported render lease; do not alter a currently running evaluator. Ordinary programmatic Workbench, not manual foreground play or Vulkan evidence.

```text
python make.py PLANES
--path PROJECT --audio-driver Dummy --rendering-method gl_compatibility --resolution 1440x900 --disable-vsync --log-file OUTPUT/native-render.log --script Graphical.gd -- PLANES OUTPUT
python verify.py PLANES OUTPUT --native-lib PROJECT/addons/cybersand_native/bin/cybersand_native.windows.x86_64.dll --receipt verification.json
```

The second line is the Godot console executable argument list. Output contains 15 actual native sample rows, three matched named-start exact resets and 12 genuine 1440 x 900 framebuffer captures. The private raw material planes, named starts, log and images remain private; only this recipe, verifier and sanitized hashed summary are retained publicly. Admit only two newly tested material identities, Mycelium (155) and Living Spore (156); the other game materials were previously admitted. Atlas 126 to 128 of 197. Next useful variation: smaller separated timber islands and an inert gap to investigate whether a secondary daughter-spore catches and starts a separate colony; require actual newly visible material rather than assuming one exists from cap appearance.