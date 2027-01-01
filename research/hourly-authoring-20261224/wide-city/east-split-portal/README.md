# Wide City - east split-level machinery portal

1 January 2027. The last authored raised transfer ended at ordinary east passage x6600. A farther solid 5-cell material-53 machinery stem at x6946–6950 y279–322 sealed that passage at its floor. This increment opens two actual distinct east/west travel windows in the stem (21 cells high above, 18 below), separated by an 80×5 Steel-62 landing at x6910–6989 y300–304. It is not a scripted door or an engine change. The upper option is a normal timed Acrobat jump, crossing and drop; the lower option is an ordinary no-jump walk. Both reach existing east floor and return through the lower opening. The new connection is deliberately local, not a whole-city route claim or a new high-roof connection.

Parent Play 9051d17af521ba1d948e1ea77572b71a6ace6730fb621b8b2a73389c5bac3162, candidate da763d5dc0b7a79a7eccde3e3e505cb7b02886eedf68ebc1c308e55698b38c3a (8192×512). Exact full-plane comparison shows 375 Empty→Steel, 195 material53→Empty, 25 material53→Steel (595 total), no other cell-byte changes. Previously published rear framing recipe 818e3ae1a8480b2be698881cdd59e78c28ec99784703471bad6ee6da4858f4b9 retained exactly: 139 rear rectangles. All six authored actors and 870 setup edit stamps preserved, unchanged prior route geometry and floor. No load/stress or real-world structural claim.

## Actual native movement

Pinned prior Matterworks Godot 4.7/Rapier2D 0.35.2 runtime (seven executable/source identities in evidence.json). All three native arms use exact saved starts validated by a real named save/reopen before the witness-only local spawn of Acrobat #4 at (6600,305), the preceding known east lower passage. The authored start remains unchanged. Normal action gateway, gravity, grounded state and collision, no teleport or impulse override.

| Actual grounded marker | Native result |
| --- | --- |
| Upper west approach | t159 x6853.47 y318.66 |
| Raised landing | t227 x6941.11 y294.26 |
| Upper doorway crossed | t253 x6960.44 y294.19 |
| East lower floor after drop | t298 x7039.53 y311.83 |
| Return west below landing | t408 x6884.61 y319.11 |
| No-jump east lower exit | t264 x7040.00 y318.70 |
| No-jump return west | t377 x6883.87 y318.11 |

Upper 5/5 marks, exit 0, 895 accepted submissions; lower 2/2 marks, exit0, 826 accepted. Matched stock no-jump arm accepts normal movement but never passes x6946, ends x6940.84 y318.58 at t901, phase0/exit3; 32 samples through t160 exactly match the candidate's approach. No physical actor route outside these scopes or human-controlled play claim. An archived headless positive/negative proof demonstrates the actual collision change rather than simply repainting rear art.

## Reproduce

Run make.py with the private prior east-underpillar-transfer fixture's directory (containing candidate.play and candidate-setup.json) and the already published east-underpillar-rear-framing/frame-recipe.json file. The generator rejects wrong parent/frames, guards original materials and floor, and rebuilds both editable private starts. Use the exact pinned runtime and route.gd with Godot console headless Compatibility + Dummy audio; WIDE_FIXTURE=this private fixture, WIDE_RECIPE=its frame-recipe.json, WIDE_ARM=candidate|stock, WIDE_ROUTE=upper|lower, CLASP_RENDER=0 and CLASP_WIDE_PROOF=separate arm output directory. Isolate app-data/local/temp before launching. Candidate upper/lower exit0 and stock lower exit3; then verify.py FIXTURE RUNTIME PREVIOUS_REAR_EVIDENCE.json checks every changed byte, six actors and 870 edits, exact parent frame, known same runtime and three native receipts. Optional static capture uses CLASP_RENDER=1 only with the existing shared GPU lease, previous isolated desktop helper and the same camera. Raw map planes, saved maps, private screenshots/profiles/logs are not published. Further visual support/joint framing may be useful if the landing reads too detached; next meaningful physical link is the eastern roof/service zone, not another test of this same portal.

Actual 1440x900 DevRig GTX1650 SUPER Compatibility viewport at camera origin (6810,220), 290%: original overhead body and paired cyan lamps remain clear, landing and both open vertical clearances are legible; new steel shelf still reads as floating and lacks intentional near-rear frame supports. Next visual pass should mount it without making either path physical obstruction. The first static crop clipped the left of the landing; a camera-only repeat corrected it, with no gameplay replay. Evidence records only corrected native screenshot SHA.
