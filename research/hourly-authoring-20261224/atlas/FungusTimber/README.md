# Atlas #18 — Fungus timber colonization

This is a bounded, fictional CyberSand gameplay material witness, not a real biology model. It demonstrates legacy Fungus (18) converting existing Wood (7) rather than creating an open passage, contrasted against Plain Wall (1) and unseeded Wood. The three matching 512×512 editable starts contain an enclosed 20×9 material block in an identical basin. One pre-authored Fungus cell replaces the center of the block in the seeded arms. No feed, player tools, or live actor is required.

| Arm, observed native cells | t0 | t16 | t64 | t128 |
|---|---:|---:|---:|---:|
| seeded Wood: Fungus | 1 | 28 | 30 | 30 |
| seeded Wood: Wood | 179 | 152 | 150 | 150 |
| seeded Wall: Fungus | 1 | 1 | 1 | 1 |
| seeded Wall: total Wall | 274 | 274 | 274 | 274 |
| unseeded Wood: Wood | 180 | 180 | 180 | 180 |

Native graphical and separately executed native headless counts match every sampled row. The 95 basin Wall cells remain intact. In the seeded wooden block all 180 stock sites remain occupied, so this is **conversion, not timber clearance or a proven physical route**. The unchanged Wall and unseeded Wood controls retain their exact complete material plane. At t64 the positive patch reaches the bottom edge of the block; t128 material IDs persist. The geometry is fixed and no general growth guarantee is inferred.

Twelve actual 1440×900 native Workbench frames were reviewed comparatively: a single purple speck becomes a visibly spreading purple patch in brown timber; the Wall control shows only its tiny original purple point, and unseeded timber remains visibly brown. Animation is distinct from cell identity. All three ordinary named-baseline save/load/reset operations restore the exact 262,144 material IDs. The same geometry at smaller absolute coordinates in an exploratory 64² diagnostic produced 27 rather than 30 Fungus; seeded propagation is therefore not assumed coordinate-invariant. The matched 512² result is the admission evidence.

A map author can use the contrasting materials to create readable contaminated timber storage around uncolonized Wall partitions. Growth extent is bounded by the verified fixture; do not assume the material opens rooms, transmits a signal, or models realistic biology.

Runtime: Deckwalker package cca90f792582099047a5809de7c142fdd81883b1, embedded native source 4a45d2381a54532edbcf67304cd76afaf795ad81 and tree 14436285883b55ee3358b162c730d48ef6ea3f0c, Godot 4.7, Rapier2D 0.35.2, NVIDIA GTX 1650 SUPER OpenGL Compatibility. Native worker count 1, WaveFlow disabled in this fixture. All captures from an isolated inactive desktop using the existing exclusive GPU lease.

Reproduce in a disposable copy of the exact evaluator project with a separate user profile: run python make.py <fixture-dir>; copy Graphical.gd to the copied project and start the native Godot console with --rendering-method gl_compatibility --resolution 1440x900 --disable-vsync --log-file <visual/native-render.log> --script res://Graphical.gd -- <fixture-dir> <visual-dir>. Preserve lease receipt. Headless.gd independently creates identical translated geometry without the graphical workbench. Run it with --headless --script res://Headless.gd and record output in headless.txt. Run python verify.py <run-root> to compare authored IDs, sampled counts, full reset hashes, native identities and image headers. Only sanitized receipts and source are published; original raw frames remain private.
