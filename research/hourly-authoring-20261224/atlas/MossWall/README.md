# Atlas #97 — Moss Wall: decorative game ledge and open route (headless only)

A moss-textured decorative solid can be useful for cave and forest dressing, but an author needs to know if it also behaves as a blocking Play cell. This isolated **fictional cell-game** fixture compares a 128x4 Moss Wall ledge (#97) with the same-size ordinary Plain Wall ledge (#1), plus a Moss Wall gap built from the same 512 moss cells rearranged into two side strips. All three begin with an identical 64-cell finite Dust (#14) charge above the ledge and a matching Plain Wall lower catch floor. No feeds, reactions, actors, real-world material claim, or runtime changes.

Native CPU outcomes, 512x512, one worker, WaveFlow off:

| Case | t32 departure from spawn | t96 in band over ledge | t96 below ledge | t192 near lower floor |
|---|---:|---:|---:|---:|
| Moss ledge | 64 | 64 | 0 | 0 |
| Plain ledge | 64 | 64 | 0 | 0 |
| Open Moss Wall gap | 64 | 0 | 64 | 64 |

Both solid ledges hold all 64 cells above at t96 and t192 with identical measured region populations. All cases preserve the complete material-ID census at every checked tick, including 512 Moss Wall cells in both moss arms and 64 Dust cells in every arm. The gapped specimen uses the same moss stock, not a weaker or deleted material. This distinguishes genuine native movement/retention from a static authored illustration. No continuous path, structural strength, chemistry, or real-world moss growth claim; the observed decorative solid behaves like Plain Wall for this particular bounded loose-cell interaction. For map authoring, use a rear plane rather than Play if the moss is only visual and should not block these cells.

Exact native runtime identity: previously retained Deckwalker package cca90f792582099047a5809de7c142fdd81883b1, native source 4a45d2381a54532edbcf67304cd76afaf795ad81, DLL SHA256 4986bf6b1e39ce3829abd5a332409b93e9ead01b908b827555cda9bce8dc6496; Godot console official 4.7 SHA256 d8055fb8c7e7f5010d7439ec69be051554055dae55a265f8647bd7301c34161c. Actual native exit 0. Twelve complete native count/region/hash rows independently verified; three authored plane SHA256s in verification.json. The initial run lacked a spawn/ledge-contact band measurement; the final run adds those checks and proves movement; only the final receipt is used for evidence.

Reproduce the CPU run on an isolated native project with the exact DLL and normal extension list, separate application/temp profile, copy cases.json and Headless.gd and run the Godot native console --headless --path <project> --script res://Headless.gd > headless.txt, then python verify.py <run-directory>. Generate three schema-2 authoring planes with python make.py <fixture-directory>. Graphical.gd is staged only, not executed; later use a verified owner-free shared DevRig GPU lease, full retained evaluator, ordinary Workbench native named load/step/capture/reset, compare all complete sampled counts and zones to verification.json, inspect actual captures and exact unstepped reset before any admission. No render claim. Roster remains 132/197; Moss Wall #97 status remains not_started.
