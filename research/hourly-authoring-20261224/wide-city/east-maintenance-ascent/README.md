# Wide City — east maintenance ascent

31 December. A new **connected district transition**, not another look at the old inspection deck. The exact prior framed Play parent is `d3d52d18ff58b00c6be2148b3d7819bc19ef74babc3ba50a90aff7646fb595d3` (8192×512). All six original actors, actual original actor starts, 870 source setup edits, and 105 original decorative rear rectangles are preserved. The new candidate is `d6b3d9520e14e405fa89cced7ddad8cbd9bb0da4bf30a10ed28bc338223cdf7e`.

The exact parent reveals a continuous lower passage at y323 east of the earlier x5960 landing and an existing upper machinery deck/roof at x6096–6172, y247. Only 430 previously empty Play cells east of x5999 are added as three jump-accessible steel landings: x6000–6037 y300–304, x6046–6077 y283–287 and x6068–6083 y266–270. The last connects into the existing machinery deck approach. The earlier inspection catwalk and its west/east access remain geometrically untouched; no cut, actor insertion, collision or engine parameter change. The old lower lane remains available independently of the new ascent. The prior decorative layer is carried forward unchanged rather than adding another decorative framing exercise.

## Real native matched traversal

Godot 4.7 / Rapier2D 0.35.2, exact preceding pinned Matterworks runtime. All four arms load their actual named layered Workbench starts using normal Save/Reopen. The witness-only local Acrobat #4 start is (5690,338), previously proved on the old lower slope. This relocation is **not saved** in either editable start; the full original actor roster remains. The same ordinary Workbench action gateway, steering, normal pressed/released jump buttons and phase logic run in candidate and unchanged stock upper arms. No teleport or artificial impulse.

| Native accepted stage | Candidate |
|---|---|
| Old lower approach east landing | t243 (5964.49,315.84) |
| First transfer contact | t314 (6007.97,295.97) |
| Second transfer contact | t346 (6061.98,271.12) |
| Third transfer contact | t400 (6084.91,250.26) |
| Existing upper machinery roof | t486 (6124.50,242.62) |
| Next upper district | t510 (6140.25,242.06) |
| Grounded return to prior lower district | t679 (5883.51,324.34) |

This is a genuine connected local ascent and return. The intermediate marks are native grounded/contact observations during motion, not claims that the Acrobat rests indefinitely on every ledge. All seven marks and the final returned grounded position passed, with 1,603 accepted action submissions. The unchanged stock upper arm reaches the same spatial lower launch window at t217 (5960.45,313.43), then cannot reach the first elevated landing: at t338 its final grounded position is (6016.02,316.72), phase 1 and explicit failure.

The separate no-jump lower matched arms both reach the next room independently: candidate at t337 (6130.79,318.82), unchanged stock at t342 (6130.55,312.67). Their native traces are **not identical**, but both complete the physical horizontal route with no jumps and preserve the same actual named start. Do not assume that identical starting actor coordinates force identical Rapier trajectories even in distant geometry.

### Exploratory learning retained

- A first design extended the old upper catwalk and tried to spawn freshly at a prior sampled upper grounded position. The actual actor oscillated and never advanced, despite the previous route having genuinely passed through that location. A traversal sample is not automatically a valid fresh actor spawn. That design also risked changing the existing east jump-access gap; discarded.
- The east-only three-landing correction initially used short 4+4-tick button holds. The first physical jump hit the side of the raised platform and fell back to the lower lane. Holding the normal first jump for 12 ticks, releasing briefly, and holding the second for 14 ticks (ordinary native controller actions) made the ascent work. Preserve control timing as part of the witness, not a new movement mechanic.
- The connected room is qualified for this local route only, not traversal of the entire city from original actor spawn, all possible player routes, human play or the structural-support mechanics of these intentionally simple platforms.

## Reproduce

Run `python make.py PRIOR_FRAMING_FIXTURE` from a private directory beside the published source (the specified prior fixture supplies `baseline.play`, `baseline-setup.json`, and `frame-recipe.json` generated from the earlier exact recipes). The generator validates the exact parent SHA, actual prior floor/pillar/roof checks and all new cells originally empty, emits recipe and candidate/stock source-derived baselines locally, and retains the original rear document. Raw maps, actor saves, actual screenshots and local profiles are not included.

Use the exact pinned private Workbench project with runtime file identities in `evidence.json`. Run the ordinary Godot console with headless Compatibility and Dummy audio, supplied `route.gd`, `WIDE_FIXTURE` to these generated pairs, `CLASP_RENDER=0`, `WIDE_ARM=stock|candidate`, `WIDE_ROUTE=lower|upper`, and isolated `CLASP_WIDE_PROOF` and user data folders. Name the four witness output folders `candidate-upper-v2`, `candidate-lower-v2`, `stock-upper-v2`, and `stock-lower-v2` in the private fixture root; each stores the actual `native.log` and `gallery.json`. Candidate upper/candidate lower/stock lower exit zero; stock upper must exit 3 as a real negative. Use `python verify.py FIXTURE RUNTIME --receipt evidence.json` for the exact 430-change cell guard, actor/setup equality, runtime pin, all four native receipt checks and trace bounds. The two previous failed exploratory receipts are optional local evidence, not inputs to the candidate.

A single optional visual witness uses `CLASP_RENDER=1` with an approved isolated private GPU capture workflow and shared lease; output remains private. The native movement claims above are headless.

The optional actual native viewport on DevRig succeeded using the existing private desktop GPU lease, NVIDIA GTX1650 SUPER Compatibility, 1440×900. The review shows the lower lane and raised existing machinery destination clearly, with the new third steel landing contiguous to the existing platform. The first two steel pads are still visually floating in this minimal geometry and need purposeful mounting art in future district finishing; the native Play mechanics are the admitted result, not polished structural-support aesthetics. See actual capture SHA in the evidence. Pass `--visual PRIVATE_CAPTURE_DIR` to the verifier to include that private static witness digest.

