# Qualification receipts

Runtime pinned to Windows evaluator CyberSand source `c641a3b065cbe77e03f87c68db23adf7edd1cb1c`, Godot 4.7 stable, Rapier 0.35.2. Stock codec and layer suites: 176 + 111 checks, zero failures. All three maps render-tested on the GTX 1650 Super at 1280×800 using ordinary Workbench, fresh isolated profile and stable camera. Each CYSSTRAT save ran ordinary Load and native snapshot, then ordinary Save and redecode. Authored Play baseline and complete decoration document matched. Decoration is static and has no actor/physics authority.

| Map | CYSSTRAT save SHA-256 | Background / Effects / Scripted rectangles | Sampled graphical differences, hide one layer¹ | Full vs Play-only¹ |
| --- | --- | --- | --- | --- |
| Glassroot | `6757ae20631e0700f09df42d0a36d5ce05dd02d4fb1eea66ef05c42c56c58f69` | 5108 / 116 / 2295 | 36156 / 5884 / 9501 | 83966 |
| Lumen | `bbdc35688be00668653bb8a5a18b8e70a9e2b13934ce3b57734106491cbd53c3` | 671 / 40 / 1437 | 49020 / 423 / 4639 | 87232 |
| Siltglass | `433970f487e58c08d442cb7cef134c136b50e0337511ac13d697326e31cc0894` | 877 / 584 / 1010 | 20330 / 3948 / 5881 | 78474 |

¹ Native framebuffer RGB comparison sampled every second x and y in a fixed inner rectangle at a paused start. These differences are visibility evidence, not an exact affected-material census or additive layer pixel counts; the Play-only treatment also switches presentation. The public PNG pair is cropped to the playable view after capture.

Playable ZIP SHA-256 `86d3727579a03c53c6fa53b66126e4ef43542d5d45621ab375385c2cc9ffcf78`, 18 verified files. Privately retained: source planes, exact save digests, native snapshots/receipts, Control replay evidence, and full transient profiles. Published: sanitized measurements, art critique and stage/cropped render evidence only.
