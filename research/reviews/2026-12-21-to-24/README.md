# ACAC Workbench review and reusable source archive · 21–24 December 2026

This archive keeps authoring data in Git independently of gallery publication. It does not add public gallery cards, alter ratings on the site, or modify a CyberSand map.

- [Visual review ledger](visual-reviews.csv): 2,360 decisions across 2,352 distinct IDs. A repeated ID is a separate review pass, not an extra asset. The 1,166 Blackout Depot stamps retain all six original scores. The other datasets use pick, situational, or hold, with an individual note.
- [Authoring pack](material-planes.zip) and [index](material-plane-index.csv): 2,637 exact material planes, including one matching plane for every reviewed ID, plus verified scene sources without individual ratings. ZIP members are original-size unsigned 8-bit row-major CyberSand material IDs, one byte per cell, with 0 empty. The index gives dimensions, source type and SHA-256. Decode a single member, confirm its byte length equals width × height, and use the same material catalogue when importing. Do not use a decorative plane as collision without intentionally authoring and testing Play.
- [Scene witness index](verified-scene-evidence.csv): 472 recorded graphical Workbench captures across the scene series. A capture is not, by itself, a review or a traversal test.
- [Three Routes technical screen](three-routes-technical-screen.csv): all 524 returns, with syntax and painter disposition and measured opening alignment. These are technical observations, not visual scores.
- [Canvas source lineage](canvas-lineage.json): all 106 already-published Astra Canvas entries regain an artifact association. Only the 75 direct job records get a source batch and job ID. The other 31 are checkpoint, composite or recovery artifact associations; they are not guessed single-job IDs. Gallery IDs, scores, art bytes and routes are unchanged.
- [Verification totals and pack digest](manifest.json).

## Review passes

| Pass | Pick | Situational | Hold |
|---|---:|---:|---:|
| Blackout Depot, six axes | 665 | 446 | 55 |
| Overnight brushes, first round | 185 | 296 | 223 |
| Overnight tiles and scenes | 136 | 107 | 30 |
| Overnight canary, earlier pass | 4 | 10 | 2 |
| Overnight Astra stamps | 60 | 41 | 9 |
| Late Astra route connectors | 10 | 12 | 5 |
| Joinable District Astra | 31 | 29 | 4 |

Earlier reviews already published in the website repo are reference inputs, not another private backlog: [Canvas assessments](https://github.com/techrote/techrote.github.io/blob/11c18f71ae1e61cb69148269979dd8d3b6771eae/acac/assessment.json) and [Asset Shelf ratings](https://github.com/techrote/techrote.github.io/tree/11c18f71ae1e61cb69148269979dd8d3b6771eae/acac/asset-shelf/ratings).

## Authoring findings

- **Judge the space inside the portals.** All 27 late Astra scenes hit both requested exterior openings, yet five were held for internal route readability. In the Joinable District batch, 43 of 47 constrained outputs hit all requested targets under the inset screen. The 17 unconstrained outputs are reported separately. Clearance at an art seam does not establish that an actor, vehicle or moving load can actually get through.
- **Use distinct anchors, not repeated façades.** Best first joins: late Tram–Winch connectors-10 (one supported deck and two distinct room identities), Turbine–Ascent connectors-02 (alternating supported ledges) and Optics–Loop connectors-06 (two apparent ladder links). Joinable 0004, 0023 and 0046 offer a stair shaft, a pump hall and a counterweight crossing. Verify any return lane in Play.
- **Aspect follows the job.** Wide side elevation worked best for crossings and room-to-room links; tall layouts supplied believable vertical distance. Thin layouts are better as short transit or machine-detail donors than as entire rooms. A strict side elevation brief removed most camera-angle ambiguity but did not prevent an enclosed façade or a floating assembly.
- **Stamps need believable placement.** Strong dock frames, cooling banks and fused-rock pumps worked on both test backings. Several cisterns shifted to oblique views or lost their silhouette. Thin vegetation succeeds when the growth has an edge or root of its own; the host wall or trellis should not be baked into the brush.
- **Keep provenance through export.** The shipping Canvas publisher historically used source IDs to form titles and omitted the link field. The tested [lineage helper](tools/canvas_lineage.py) joins stable gallery IDs against exact publisher image digest, model and dimensions, emits only safe provenance keys, and refuses conflicting links. Future assets should carry a stable source artifact reference. Add a batch/job identity only when a receipt proves it. For derived work retain/checkpoint contributor lineage instead of inventing a single source job. The website itself has not been changed by this archive.

No raw model replies, provider identifiers, prompts, private profile paths, screenshots, or account data are required to reuse this pack. Quality holds remain preserved as source evidence and are not automatically selected for gallery display.

- [Astra Placement A/B: 94 Workbench reviews and source planes](placement-ab-astra/README.md).

- [ACAC059 Astra: 83 previously unrated Workbench candidates](acac059-astra-candidate-completion/README.md).

- [ACAC052 Astra: 71 previously unrated Workbench candidates](acac052-astra-candidate-completion/README.md).
