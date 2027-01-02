# Atlas #15 — Mite timber clearance

**Scope:** native graphical Workbench qualification of existing fictional Mite (15), Wood (7), Wall (1). No new IDs, production engine implementation, realistic biology or claim of wider behavior. Candidate predecessor is MiteTimberCandidate; this retains its three controlled fixtures but translates them to the regular 512 × 512 Workbench baseline. This does not replace the candidate's independent 64 × 64 headless result.

**Playable map mechanism:** an intentionally seeded Mite can remove a sacrificial timber plug or short barrier, exposing a passage or releasing a later stock movement. Use a wall-lined chamber where uncontrolled retreat is undesirable, and do not assume a timer: the observed moving Mite consumes a contiguous wood strip, but its path/readiness depends on geometry and initial state. A same-shape wall plug must remain intact; an unseeded wood plug must remain intact. No downstream sensor/stock movement was actually tested: this is the gating mechanism witness, not a claim of a completed causal chain.

**Exact observed native results** (ordinary step ticks):

| Arm | 0 | 16 | 64 | 128 |
|---|---:|---:|---:|---:|
| Mite + Wood, stock Wood | 20 | 15 | 0 | 0 |
| Mite + Wall, stock Wall | 20 | 20 | 20 | 20 |
| No Mite + Wood, stock Wood | 20 | 20 | 20 | 20 |

All supports retained 95 Wall cells; wall-control total was 115 Wall cells. One Mite survives each seeded arm at all samples, and moves; no Mite appears in control. No-Mite material plane hash remains identical. Standard named baseline reload returned **all 262,144 material IDs exactly** to the initial capture in every arm. All 12 genuine native PNG captures were visually inspected as a contact sheet: positive strip disappears, wall and no-Mite strips remain visible, changing Mite position/colour is visible. Evidence is intentionally not inferred from headless simulation or mock drawing.

**Runtime:** packaged Deckwalker  cca90f792582099047a5809de7c142fdd81883b1; native embedded source 4a45d2381a54532edbcf67304cd76afaf795ad81, tree 14436285883b55ee3358b162c730d48ef6ea3f0c. These are separately recorded identities, not a claim of identical source revisions. Godot 4.7, Rapier2D 0.35.2, NVIDIA GTX 1650 SUPER OpenGL Compatibility. Native worker count 1, Workbench WaveFlow disabled in this small controlled witness.

**Reproduction:** copy exact evaluator's project into a fresh disposable directory; use isolated APPDATA, LOCALAPPDATA and temp, and acquire approved native capture lease. Run python make.py <fixture_dir>; copy Graphical.gd into isolated project; launch exact native Godot console with its isolated project path, --rendering-method gl_compatibility --resolution 1440x900 --disable-vsync --log-file <visual/native-render.log> --script res://Graphical.gd -- <fixture_dir> <visual_dir>. Record stdout/stderr and lease exit. python verify.py <run_root> validates all receipts and frames. verification.json retains receipts and PNG hashes; raw PNGs preserved as separate actual evidence. No fresh native admission or performance conclusion outside this specific witness.
