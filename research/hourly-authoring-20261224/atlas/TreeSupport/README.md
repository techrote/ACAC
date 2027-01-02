# Atlas #167/#168 - Broad Oak and Spire Tree support

Four matched fictional CyberSand native Workbench starts put one seed at (256,339) immediately above a 160x24 slab of Packed Earth (56), or an equal Plain Wall (1) slab. The same 162x4 Wall foundation remains under each bed. No mature tree is painted; no extra feed, actor or tool. This is a bounded substrate comparison, not real botany.

| Material, substrate | t0 | t128 | t256 | t512 | t1024 (headless only) |
|---|---:|---:|---:|---:|---:|
| Broad Oak (167), Packed Earth | 1 | 802 | 1258 | 2033 | 3766 |
| Spire Tree (168), Packed Earth | 1 | 758 | 1182 | 1875 | 3674 |
| Broad Oak, Plain Wall | 1 | 191 | 191 | 191 | 191 |
| Spire Tree, Plain Wall | 1 | 147 | 147 | 147 | 147 |

Both soil trays show 3,840 -> 3,535 Packed Earth and two occupied material #14 cells by tick128, then those counts stay unchanged through tick1024. The 648 foundation Wall cells remain unchanged. All 4,488 Wall cells in each control remain unchanged. The wall controls do construct small crowns/trunks from their initial seed, then plateau under these conditions; they are **not zero-growth controls**. No universal soil-conservation, exact nutrient-transfer, physical tree-felling or unsupported-substrate claim follows.

Native Workbench vs separately executed native headless full-world material counts match all 16 shared sampling rows. Actual graphical capture at t512: Broad Oak bounds x243..274 y240..363, Spire Tree x237..274 y220..363; thus Spire extends 20 cells higher in this specific start, although Broad Oak has more tree cells. Oak visual forms a broad woody column and rounded fork, Spire a taller narrower woody column, each roots into its fertile bed. Wall arms produce tiny stunted growth visibly above the masonry. These are juvenile snapshots, not evidence of mature canopy morphology. All four ordinary named-baseline save/reopen/reset operations restore the exact entire 512x512 material ID plane. Native whole-world t1024 is separately measured, not a claimed graphical result.

A map author can use the paired species to create larger, contrasting woody silhouette growth in fertile planters and constrained small-growth specimens on masonry. The wall comparison is a useful warning that depositing tree seeds on solid architecture does not necessarily prevent initial growth.

Runtime: Deckwalker package cca90f792582099047a5809de7c142fdd81883b1; embedded native source 4a45d2381a54532edbcf67304cd76afaf795ad81 and tree 14436285883b55ee3358b162c730d48ef6ea3f0c; Godot 4.7, Rapier2D 0.35.2, NVIDIA GTX 1650 SUPER OpenGL Compatibility. One native worker, WaveFlow disabled. Actual rendered frames from isolated unswitched desktop under existing exclusive GPU lease; raw frames remain private.

Reproduce using a disposable copy of that exact evaluator with a separate user profile. Run python make.py <fixture-dir>. Copy Graphical.gd and Headless.gd to the copied project. Run the native console with --headless --script res://Headless.gd and retain headless.txt. Independently run with --rendering-method gl_compatibility --resolution 1440x900 --disable-vsync --log-file <visual/native-render.log> --script res://Graphical.gd -- <fixture-dir> <visual-dir>, preserving the lease execution receipt. Run python verify.py <run-root> to check complete sampled counts, reset hashes, actual image headers and source-qualified observations. Only fixture source and sanitized receipts belong in Git.
