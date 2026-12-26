# Grate Openings: Chainlink and Steel Pipe

In this CyberSand Workbench fixture, a solid painted Chainlink divider looks porous but does not let Water through. Use actual empty cells when authoring a grate or punctured pipe that needs to drain.

| Divider | Receiver Water at t0 / 8 / 32 / 96 / 192 |
| --- | ---: |
| Chainlink (67), solid | 0 / 0 / 0 / 0 / 0 |
| Chainlink, two low slots | 0 / 0 / 54 / 212 / 317 |
| Steel Pipe (68), solid | 0 / 0 / 0 / 0 / 0 |
| Steel Pipe, two low slots | 0 / 0 / 54 / 212 / 317 |

All four use the same 512×512 tray, 512 starting Water cells, Wave Flow, and a five-cell-thick separator. The positive arms remove two slots of heights five and six cells. The receiver counts occupied Water cells at x ≥ 110 in the sampled crop, not water mass or a flow rate. Full dividers retain 310 cells; slotted dividers retain 255, with identical masks throughout. Equal curves here show the opening geometry matters in these starts; they do not establish similar behavior under pressure, reactions or destruction.

Replay: generate the starting planes with make.py; run Suite.gd against Workbench 047a8d743f8f in separate headless and Compatibility profiles. verify.py compares all five tick snapshots, exact 512×512 reloads, and twenty native GTX 1650 SUPER render digests. Only sources and sanitized fingerprints are retained here.
