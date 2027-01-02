# Mite Timber — native headless candidate (not admitted)

Fictional CyberSand gameplay material Mite (15). A single Mite on a one-cell-high floor meets a 20-cell stock strip. Three matched 64×64 native worlds differ only in stock identity or presence of Mite. All stock disappears by tick 64 with Mite + Wood; inert Wall stock does not disappear, and Wood without Mite persists. This is an in-game AI cell rule, not real-world pest or material guidance.

| Arm | t0 | t16 | t64 | t128 |
| --- | --- | --- | --- | --- |
| Mite + Wood | 20 Wood | 13 Wood | 0 Wood | 0 Wood |
| Mite + Wall | 115 Wall | 115 Wall | 115 Wall | 115 Wall |
| Wood alone | 20 Wood | 20 Wood | 20 Wood | 20 Wood |

Mite count remains 1 where seeded; boundary Wall count remains 95 in Wood arms. The native diagnostic samples also return physical state hashes; they are not spatial images or full reset proof. The second headless run reproduced exact prior positive and wall control hashes, and added the no-Mite control.

Reproduce in a separate retained Deckwalker-cca90f792582 packaged Godot project using Godot 4.7 stable and the exact native binary SHA-256 4986bf6b1e39ce3829abd5a332409b93e9ead01b908b827555cda9bce8dc6496. Runtime provenance source_commit 4a45d2381a54532edbcf67304cd76afaf795ad81, source_tree 14436285883b55ee3358b162c730d48ef6ea3f0c. The earlier Spore Nursery recipe labels a separate source pin; do not infer source equivalence from the matching binary alone.
```
Godot --headless --path PROJECT --audio-driver Dummy --script Headless.gd
```
Next: produce native graphical ordinary Workbench evidence of the moving dot and consumed stock with exact named-start reset. No graphical claim or roster advancement until then. Exact ACAC #2 base 520997d6276d37d9c687c5a4f9d7532ac930e174, roster 128/197, Mite remains not_started.
