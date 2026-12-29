# Cullet Interlock: material arrival releases a second glass bank

A 512x512 editable Workbench start for a factory designer: let a small, physically delivered pilot grain authorize a larger output. This is a native, finite cascade, not a recurring clock or an accumulator. The authoring recipe uses current 16-bit material IDs with a separate finish byte.

| Bay, left to right | Input | What changes |
| --- | --- | --- |
| 1 | Brine touches Brine Probe 287 | Diode Plates 294 carry the level to a pilot Drop Glass 300. Its Cullet falls one cell wide onto Glass Counter 290, which energizes a separate 44-cell diode bus above the output bank. All 20 output Drop Glass cells release as Cullet into the collector. |
| 2 | Fresh Water instead of Brine | Pilot and output bank stay intact. |
| 3 | Brine, interrupted upstream diode row | Pilot and output bank stay intact. |
| 4 | Brine, solid baffle inside the pilot shaft | Pilot drops, but Cullet remains above the Glass Counter. The output bank stays intact. |

## Native observation

At tick 8 the two electrically intact Brine bays had released one pilot cell each; the fresh-water and severed-wire controls retained theirs. At tick 48 all four secondary banks still held 20/20 cells. The intact bay had released and collected all 20 output Cullet cells by tick 72. At tick 416 the other banks still held 20/20, and the blocked bay still had its pilot grain high in the shaft. The held-grain result distinguishes a real transport handoff from an independent delayed trigger. The sensor denotes **presence**, not the number of grains, and both glass actions consume the authored cells. It needs a reset or replacement stock, not just another pulse. Do not use these windowed observations as an exact per-cell latency specification.

## Reproduce

1. Run 'python make.py' to generate the ordinary schema-2 material/finish plane and suite metadata.
2. Run 'Suite.gd' as a Godot script in an isolated writable profile using a compatible CyberSand Workbench project/bridge. Set 'LIVING_ATLAS_ROOT' to the fixture directory and leave 'LIVING_ATLAS_FRAMES' empty for headless; for graphical capture point it at a private 'Render' directory, with Compatibility enabled.
3. Run 'python verify.py' to reconcile the headless and graphical reads, exact full-plane reset, outputs and negative controls. The JSON omits private paths, saves and raw frame contents.

The portable lesson: keep the second signal carrier separate from the first, seal the pilot chimney against diagonal escape, and place the Glass Counter directly underneath the landing cell. The output bank here is a display of authorized material release, not a reusable valve. A reset-priority relay and an independently qualified repeatable actuator are natural follow-ups. This is a linked mechanism reference with stock IDs above the original 197-entry Atlas roster; it does not change that roster total.