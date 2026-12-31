# Gypsum Catch — board thickness changes the fictional release

This is a compact, unlettered CyberSand Workbench recipe. The game-material `water-gypsum.soak.v1` pair preserves the Water role and converts Gypsum Board (107) to Paste (20). The material IDs and rule are verified at both the tested native source `8d24de345fb70859bb09fbfa2bc53853f54634f4` and subsequent source `5e48a46470f156cd2e1b8aa67a73dcd24f253c81`. This is strictly a **fictional gameplay interaction**, not a statement about real materials.

## Build the matched fixture

Generate separate 512 × 512 schema-2 baselines. Use Plain Wall (1) outer boundary, a narrow gravity chute and a wider lower basin. The wet arms start with a 68 × 20 rectangle of Water (3) above an intervening removable material shelf. The dry arms have the same target geometry and no Water. Thick target, inert control and open-control shelf geometry are otherwise matched; the refined thin wet/dry pair differs only in 1 versus 3 rows of initial board. The catch region is x196–315, y178–233; the authoring generator is the exact geometric recipe.

The point is to establish **what actually travels downstream**, rather than assuming that a material conversion necessarily releases the stack. Four thick controls run 1024 ordinary Workbench Step turns; the two thin variants run 512. The actual displayed Workbench loads named flattened starts, verifies every initial material against the generated source ID, samples the live native region, and reloads the initial setup to require an exact full 512² ID reset. The capture frames are genuine Godot viewport images, not a reconstructed figure. Captures and local named starts are private; the source and summary receipt alone enter this atlas.

## Reproduce

Use a separate pinned private CyberSand copy with Godot 4.7 and the committed Windows native extension (SHA-256 `4986bf6b1e39ce3829abd5a332409b93e9ead01b908b827555cda9bce8dc6496`), with its matching Rapier addon. Do not change the owner's currently running evaluator or profile. First generate the planes and use the ordinary graphical Workbench via the two scripts. Make fresh private profile and output paths per run; reserve the supported GPU/desktop lease.

```text
python make.py THICK_PLANES --thickness 3
python make.py THIN_ROOT/planes --thickness 1
--path PROJECT --audio-driver Dummy --rendering-method gl_compatibility --resolution 1440x900 --disable-vsync --log-file THICK_OUTPUT/native-render.log --script Graphical.gd -- THICK_PLANES THICK_OUTPUT
--path PROJECT --audio-driver Dummy --rendering-method gl_compatibility --resolution 1440x900 --disable-vsync --log-file THIN_ROOT/visual-all/native-render.log --script GraphicalThin.gd -- THIN_ROOT/planes THIN_ROOT/visual-all
python verify.py THICK_PLANES THICK_OUTPUT --thin THIN_ROOT --native-lib PROJECT/addons/cybersand_native/bin/cybersand_native.windows.x86_64.dll --receipt verification.json
```

These are Godot console-executable arguments for the two graphical runs. Exact receipt counts are occupied material cells, not fluid-mass conservation, pressure, load capacity, collision, or user-played route certification.

## Results
The deliberately thick first attempt is useful as a **negative** release witness: 210 starting board cells become 140 Gypsum and 70 Paste by t128, and the full material-ID digest stays invariant through t1024. The water remains upstream; no Paste enters the lower catch. The dry board stays 210; the wet inert Wall shelf stays 210 and admits zero water into the catch. Removing the shelf entirely admits 1,401 Water occupied cells by t128 and 1,407 at t1024. This proves the lower basin is reachable independently of the conversion.

Reducing the membrane to one cell makes the causal chain actually work: Water first reaches Gypsum, Paste replaces 12 cells by t32, and by t128 the shelf discharges and 68 Paste cells and 1,466 Water occupied cells are observed below. At t512 all 68 Paste are still in the basin (1,429 Water cells); two isolated original Gypsum cells remain upstream. Dry thin retains all 70 board cells. This does **not** establish fully clearing the shelf, arbitrary thickness behaviour or any realistic chemistry. The three-cell variant demonstrates a retained product layer shielding underlying stock in this exact fixture; the one-cell geometry demonstrates that a sacrificial game membrane can release an existing stock into a separate chamber.

| Arm | Final tick | Gypsum | Paste | Paste in catch | Water in catch |
|---|---:|---:|---:|---:|---:|
| Thick wet | 1024 | 140 | 70 | 0 | 0 |
| Thick dry | 1024 | 210 | 0 | 0 | 0 |
| Thick wet Wall | 1024 | 0 | 0 | 0 | 0 |
| Open chute | 1024 | 0 | 0 | 0 | 1407 |
| Thin wet | 512 | 2 | 68 | 68 | 1429 |
| Thin dry | 512 | 70 | 0 | 0 | 0 |

Six separate ordinary Workbench named starts and resets and 34 native sample rows passed. All 22 authentic 1440 × 900 graphical frames were visually reviewed: the thick top changes from pale board to a thin beige band under blue water without creating any lower flood; the wet Wall control traps the water above; the open control deposits a broad blue pool below; the thin wet arm visibly loses the continuous shelf while the dry thin shelf remains. The pinned native extension and renderer are precisely identified in the receipt. This is programmatic ordinary Workbench interaction, not a human-played test, Vulkan evidence, or a current-main binary claim. Admit only Gypsum Board (107) as the new individually verified identity; the controls were already admitted. Roster 125 → 126 of 197.

