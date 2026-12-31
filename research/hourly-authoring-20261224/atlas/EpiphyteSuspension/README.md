# Epiphyte Suspension — supported drape, feed and roof loss

This is an unlettered editable interaction reference for a **fictional game mechanic**. A suspended plant can make an overhead nook visually change after the player removes its support. The matched controls test whether a detached growth is actually retired by the simulation instead of leaving a misleading floating ornament. They also distinguish optional feed from the plant's initial internal reserve.

**Status: staged, native headless only.** The exact committed Linux GDExtension at CyberSand `8d24de345fb70859bb09fbfa2bc53853f54634f4` was run using Godot 4.8. The native LFS payload SHA-256 is recorded in the receipt. No Classic/Vulkan framebuffer, owner GUI or Windows result was observed, so the Atlas roster remains unchanged. This is not a real biology experiment or a claim about other species or substrates.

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

The probe calls the actual native bridge and named Workbench baseline writer/reader, then constructs the World with its reported source SHA. After all ticks it reopens the original named setup, constructs a fresh World at tick zero and requires its entire 512² wide material/visual-state snapshot to equal the original. The verifier rejects incorrect pin, runtime hash, edited initial bytes, scheduled edit, incomplete snapshot sequence, unequal fed arms before the cut, unrelated native errors, failed controls, or reset mismatch. Four independent native runs passed 2048 turns and the save/reopen/fresh-reset checks. This is not a graphical GUI reset or a full live-physics-state serialization proof. Next step: ordinary DevRig rendering and Workbench GUI parity against this exact staged source, only when the shared capture lease is free.
