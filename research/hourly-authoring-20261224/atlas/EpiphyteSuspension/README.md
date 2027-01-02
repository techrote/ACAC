# Epiphyte Suspension — supported drape, feed and roof loss

This is an unlettered editable interaction reference for a **fictional game mechanic**. A suspended plant can make an overhead nook visually change after the player removes its support. The matched controls test whether a detached growth is actually retired by the simulation instead of leaving a misleading floating ornament. They also distinguish optional feed from the plant's initial internal reserve.

**Status: native render verified.** The exact committed Linux GDExtension at CyberSand `8d24de345fb70859bb09fbfa2bc53853f54634f4` was run using Godot 4.8, then the source-matched Windows native GDExtension and ordinary graphical Workbench using Godot 4.7. Both LFS payload hashes are recorded in the receipts. The displayed Compatibility run on GTX 1650 SUPER matched every declared headless sample and passed four actual named Workbench resets. Hanging Epiphyte (193) is now admitted individually; already verified controls retain their prior status. This is not a real biology experiment, Vulkan capture, control through the owner's physical desktop, or a claim about other species or substrates.

## Author and operate

Use four separate 512 × 512 Workbench canvases at identical coordinates. The outer one-cell Plain Wall boundary keeps the comparison finite. Each contains exactly one Hanging Epiphyte (193) at (256,80).

- **Intact:** a Wood (7) beam from x160 through351, y78–79; a Nano Feed (139) cell at each of (255,80) and (257,80).
- **Cut:** exactly the same start. Let the drape establish, then at accepted turn 1024 erase only that beam rectangle (192 × 2 cells). Advance to turn 1280.
- **No feed:** same host and seed, leave the two feed slots empty.
- **No host:** same seed and feed, leave the beam rectangle empty.

The script saves four named schema-2 setups `AtlasEpiphyte_intact`, `AtlasEpiphyte_cut`, `AtlasEpiphyte_no_feed`, `AtlasEpiphyte_no_host` in the isolated test profile. Select them in Workbench in a **separate** test profile, then step, perform the paused Cut brush edit, and reload the starting setup to restore it. No importer-generated maps, saved setups, captures or local profile data are shipped.

## Native outcome

| Arm | t0 | t128 | t512 | t1024 pre-edit | t1025 | t1280 | t2048 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Intact | 1 | 419 | 444 | 444 | 444 | 444 | 444 |
| Cut | 1 | 419 | 444 | 444 | 446 | 0 | 0 |
| No feed | 1 | 191 | 191 | 191 | 191 | 191 | 191 |
| No host | 1 | 0 | 0 | 0 | 0 | 0 | 0 |

All values are occupied Hanging Epiphyte cells, not biomass or a measured resource balance. The intact/cut arms have exact identical full native snapshots through t1024. The intact and unfed roofs retain all 384 original Wood cells throughout. Feed is optional for some initial growth in this setup; with feed the drape grows to y137 rather than y108. The two fed cells become Nano Waste by t128 in both supported arms. The unsupported start loses its living cell before t128 while one feed cell remains, so apparent feed consumption alone is not a successful suspension test.

Removing the roof produces zero original host Wood by t1025 but **does not** remove the drape instantly: its occupied count briefly changes to 446. By t1280 no live Epiphyte remains, and the former drape leaves 157 Wood and 291 Dust cells in the canvas. A designer should leave clearance underneath the growth, and avoid assuming that a cleared roof instantly makes a passage free of other material. These are exact engine observations for this fixture, not a gameplay clearance, collision or structural-load test.

## Reproduce on the pinned native Linux copy

The old reaction-atlas lab expects a schema-1 two-byte material plane; the current pinned engine rejects that baseline. This fixture uses schema 2 (little-endian ID16 plus finish8) and samples native wide snapshots (material low, visual state, material high, alpha) at eight accepted turns. Payloads are checked against the original plane before observation; they are **not** framebuffer captures.

1. Use a private copy of the pinned CyberSand `godot/` project with its exact native Linux LFS payload materialized. Use Godot 4.8, and the native extension without Rapier in that **copy's** `.godot/extension_list.cfg`; this direct cell-world probe has no rigid bodies. Do not modify the owner's running evaluator or profile. Earlier startup with the unrelated Rapier addon under Godot 4.8 emitted a compatibility diagnostic; the successful runs below did not load Rapier.
2. With that copy and a writable scratch directory, run the following from this fixture directory. Substitute the absolute source checkout, private project, and scratch directories. The schema-2 baselines are reconstructed rather than distributed.

```sh
fixture="$PWD"
python make.py "$out"
for case in intact cut no_feed no_host; do
    d="$out/$case"
    mkdir -p "$d/profile"
    h=$(sha256sum "$d/plane.v2" | cut -c1-64)
    XDG_DATA_HOME="$d/profile" XDG_CONFIG_HOME="$d/profile" XDG_CACHE_HOME="$d/profile" \
      godot --headless --path "$project" --script "$fixture/Probe.gd" -- \
      "$d" "$h" "$d/frames.bin" "$case" >"$d/run.log" 2>&1 || exit 1
done
python verify.py "$out" --engine "$checkout" \
  --native-lib "$project/addons/cybersand_native/bin/libcybersand_native.linux.x86_64.so" \
  --receipt "$out/verification-headless.json"
```

The probe calls the actual native bridge and named Workbench baseline writer/reader, then constructs the World with its reported source SHA. After all ticks it reopens the original named setup, constructs a fresh World at tick zero and requires its entire 512² wide material/visual-state snapshot to equal the original. The verifier rejects incorrect pin, runtime hash, edited initial bytes, scheduled edit, incomplete snapshot sequence, unequal fed arms before the cut, unrelated native errors, failed controls, or reset mismatch. Four independent native runs passed 2048 turns and the save/reopen/fresh-reset checks. This is not a graphical GUI reset or a full live-physics-state serialization proof. The independently executed graphical check below completes the previously outstanding native-render qualification.

## Displayed Workbench qualification on Windows

The staged headless probe is an exact-source native direct-cell witness. The separate `Graphical.gd` witness drives the actual Workbench: named baseline writer and ordinary Load, accepted native Step, the normal PAINT editor's 384-cell plan to remove the support while paused, whole-canvas native material captures, and a fresh named Load after each case. It does not draw a substitute image from snapshots. At the sampled turns the real viewport framebuffer is read after three completed draw frames.

Reconstruct the same four planes using `make.py`. Use an isolated copy of CyberSand at `8d24de345fb70859bb09fbfa2bc53853f54634f4` with the matching Windows native GDExtension (SHA-256 `4986bf6b1e39ce3829abd5a332409b93e9ead01b908b827555cda9bce8dc6496`) and its committed Rapier Windows addon. Launch Godot 4.7 using an isolated test profile, not a running player's profile or project. The following are arguments to the ordinary console executable, substituting absolute paths to the fixture, planes, private output and project; use a private desktop or authorized dedicated render environment where required.

```text
--path PROJECT --audio-driver Dummy --rendering-method gl_compatibility --resolution 1440x900 --disable-vsync --log-file OUTPUT/native-render.log --script FIXTURE/Graphical.gd -- PLANES OUTPUT
```

The private output directory must exist. All four cases run if the optional final case argument is omitted; a single-case diagnostic is not sufficient for admission. Run the separate verification command against the complete graphical output:

```text
python verify_graphical.py OUTPUT --source CHECKOUT --headless verification-headless.json --receipt verification-graphical.json
```

The verifier checks native/physics DLL hashes, source pin, the actual logged NVIDIA OpenGL device, authentic PNG signatures and dimensions, all expected ticks and cases, full initial/reset material identity, exact intact/cut pre-edit full-plane ID hashes, and the 224 independent named counts/extents against the Linux receipt (not equality of cross-platform wide visual-state bytes). It preserves discrepancies rather than changing an assertion or replacing a real frame with a synthetic visualization. No graphical images, local settings or private maps are shipped.

Visual framing crops around the overhead pocket, so it is deliberately not a claim that the bottom of the canvas is entirely cleared. The no-host and cut controls distinguish initial unsupported failure from retirement following a real player-authorable roof removal. A physically persistent brown Wood remnant of the former drape may remain in the pocket after the green Epiphyte retires; Dust can occupy other cells. This is not a full path-clearance or structural-load proof.

### Completed displayed witness, 31 December 2026

The source-matched private desktop run exited 0 on actual NVIDIA GeForce GTX 1650 SUPER (OpenGL 3.3 Compatibility, driver 616.92). All four named starts delivered 2,048 ordinary accepted Workbench Step turns; all 224 measured count/extent checks matched the Linux receipt exactly, with no differences. Every initial material ID was verified against its authored plane; all four fresh named reloads produced the same full 512 x 512 material ID array as their respective original starts. All four intact/cut samples through t1024 had identical full graphical material ID hashes. The cut removed exactly the 384-cell roof before t1025 through the normal editor transaction.

All 24 authentic 1440 x 900 viewport frames (six per arm) were visually inspected as a matched sheet. The supported fed plant visibly forms long sea-green fronds from the Wood ceiling, the unfed plant is a shorter compact drape, the unsupported seed fails to form a living drape, and the cut plant briefly hangs unsupported before the green retires, leaving a thin brown immobilized Wood skeleton. The post-cut crop does not show all fallen Dust; whole-live-world counts still prove 157 Wood and 291 Dust. No visual-state equivalence or real-world plant inference is claimed. This is a programmatic ordinary Workbench interaction witness, not a human playthrough or physical input test. See `verification-graphical.json` for actual renderer source, full material hashes, counts and all frame dimensions/SHA-256 receipts. The roster advances 124 to 125 of 197 identities; 72 remain unstarted. Next use this verified relationship in a larger linked plant-support interaction or move to another distinct unverified material family without repeating this fixture.
