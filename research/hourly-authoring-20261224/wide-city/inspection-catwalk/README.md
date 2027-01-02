# Wide Inspection Catwalk — alternate return over the condenser approach

31 December, exact immediate parent: the admitted Wide Brine Relay CYSFLAT v2 Play (`260bbec8e00a0d2312e80d23991960dd597cc2e5d28e629818a5d7fe89cce542`). The new 172-cell inspection deck spans the otherwise empty overhead space above the existing x5690–5960 service ramp. It creates an optional upper, jump-accessed return; the original no-jump lower path remains continuously usable. Original terrain, all six actors and their actual authored spawns, existing valves and 870 setup stamps are byte-for-byte unchanged in the start fixture. Only 1,140 previously empty cells are added; no engine changes. The fixed Play-material strip and four shallow underside reinforcement ribs leave the lower walking volume intact. No foreground art, shaders or labels have been added.

## Actual native traversal

Two attempts exposed useful mistakes: a late jump hit the lip, then advancing the launch reached the east lip but a two-cell stair snagged the Acrobat. Flattening the catwalk resolved that contact obstruction without changing the actor or lower floor. The candidate and stock control use the same complete 8192x512 Workbench world, native Rapier2D 0.35.2, same witness control logic, and identical six actor list. For this localized witness only, Acrobat #4 is started on the original west approach at (5690,338); the published recipe and fixture generation preserve the real original spawn. No teleport, hidden collider, repeated route matrix or physical parameter override.

| Native event | Candidate | Unmodified parent |
|---|---|---|
| Grounded east landing | t217 (5960.45,313.43) | Identical |
| Reverse and initiate normal double jump | t239 (5958.51,314.65) | Identical |
| Grounded on elevated return | t318 (5894.48,296.50) | Never; falls to old ramp |
| Grounded after drop back onto lower west approach | t462 (5659.96,342.84) | Upper stage not reached |

Candidate proof passed all four stages; 1,091 accepted ordinary Workbench action submissions. This is native automated input evidence, not human play or a claim that the entire city has been traversed from its original Acrobat spawn. No rendered run: shared GPU/foreground intentionally untouched. Original decorative layer mounting and visual quality remain for rendered review.

## Reproduction

Run `python make.py <exact-parent-v2-named-Workbench-save>` in a private isolated folder. It validates the immediate parent's actual native CYSFLAT payload hash and produces stock/candidate schema2 plane and metadata pairs for native authoring; the recipe is a scoped edit, not a raw map archive. The original starting setup is retained. `route.gd` is the tested witness, run from the pinned private Workbench project with `WIDE_FIXTURE` pointing to generated pairs, `WIDE_ARM=candidate` or `stock`, `CLASP_WIDE_PROOF` pointing to an isolated output folder, and `CLASP_RENDER=0`. Godot headless, Compatibility method, Dummy audio, independent profile. The historical log prefix is retained from the reused native harness; `gallery.json` is the actual result. `evidence.json` stores raw candidate and negative trace receipts plus exploratory failure summaries and runtime file hashes. This does not publish proprietary raw Play, actual saves, screenshots or the runtime.

Next: ordinary-zoom visual review when the shared capture lease is available; if the art reads too much like a floating platform, add purposeful attached structural framing without reducing lower-headroom or upper-jump clearance. Continue toward the next distinct district rather than rerunning this witness without a meaningful change.

