# Pulse, wire, and a one-shot output

Paint one Pulse Cell (147) against a 54-cell Synaptech (146) wire. Touch the far end to a 35-cell Memory Mesh (165) strip. The same held Workbench pocket also has three controls: replace the source with Plain Wall, cut three cells midway through the wire, or put one Inhibitor (148) just above an otherwise continuous wire. All four starts have the same output strip and deck, with no water or other source.

| Start | Cyan wire columns (t0/8/32/64/112) | Amber output columns (t0/8/32/64/112) |
| --- | --- | --- |
| Intact, powered | 0 / 8 / 7 / 19 / 20 | 0 / 0 / 0 / 0 / 35 |
| Source replaced | 0 / 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 / 0 |
| Three-cell break | 0 / 8 / 5 / 10 / 11 | 0 / 0 / 0 / 0 / 0 |
| Adjacent Inhibitor | 0 / 8 / 5 / 10 / 11 | 0 / 0 / 0 / 0 / 0 |

The first bright pulse is visible near the source even when the far circuit is disabled. Use the amber output marker rather than the presence of cyan near the source to show that a player closed the path. This design uses one Pulse Cell and no Nano Feed or external actuator; it does not prove refill behaviour, sustained output, or that inhibition erases a previously written mesh. The underlying cell-material IDs stayed fixed in each case, with all 35 mesh cells present. Cyan and amber are sampled rendered appearances, not direct counts of native auxiliary state. The sample ticks bound when the output turned amber; they do not establish the first transition tick.

## Repeat the witness

Build the four starts with `python make.py <scratch>`. On the pinned CyberSand Workbench (`047a8d743f8f362712f8b4ebbdf8de6c606a5ba2`), run `Suite.gd` with `LIVING_ATLAS_ROOT=<scratch>`, first headless and then isolated in Godot Compatibility at 1440×900 with `LIVING_ATLAS_FRAMES=<scratch>/Render`. Create that directory and direct the graphical log to `Render/native-render.log`. Use fresh profiles. Run `python verify.py <scratch>` for all 20 captures, whole-plane reset hashes and headless/graphical material parity. `probe_frames.ps1 -Root <scratch>` checks display colors at the selected wire/mesh cell centers. Both blockage arms and the no-source arm must leave the entire output purple at the sampled ticks. Actual DevRig GTX 1650 SUPER captures were inspected; the repo stores scripts and sanitized receipts, not the screenshots or user saves.
