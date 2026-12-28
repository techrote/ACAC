# East Service Crossover

An upper service bridge beyond Triage Decant's east landing, with separate
west and east lift pockets and a return along the open lower bay. The
bridge's stepped roofs, viewing bays and carried cable boxes are editable
Play material, not painted markers. In the hover line you have to enter a
lift pocket before rising, cross above the bridge floor and descend through
the far pocket to rejoin the lower approach. The original deck remains a
separate walking option. Neither lift is a teleporter or a new powered
mechanic; the Drifter uses its existing controls.

The annex adds 13,434 changed cells, only within x6441–6854, y150–316.
Nothing in the lower deck at or below y317 changes. The recipe checks that
the two lift apertures, 244-cell upper corridor and 347-cell lower corridor
are continuous empty clearance in the material plane. Earlier Decant and
west-side Equalizer are not replaced. No changes are made to the published
map, actors, engine or rear art.

## Rebuild and use

1. Use the pinned archived 8192×512 Wide City Play plane. Generate
   `decant.json` from the neighboring `triage-decant-annex/make.py` using the
   published `triage-intake/intake.json`. Run
   `python make.py ARCHIVED_WIDE_PLAY_U16 decant.json candidate.json`.
   It verifies both the original and applied Decant hashes before creating
   the ordered, editable recipe.
2. Run `roundtrip.gd` as the original archived Workbench SceneTree script
   against the pinned fixture with `res://scripts/clasp_wide_city_v3.gd`.
   Set `CLASP_WIDE_DATA` to the fixture, `SUTURE_DECK_RECIPE` to the candidate,
   `SUTURE_STOCK_RECIPE` to `decant.json`, `SUTURE_DECK_VARIANT=1`, and
   `CLASP_WIDE_PROOF` to a new output directory. Use an isolated profile.
3. Set `SUTURE_MANUAL=1` to fly the existing Drifter using ordinary controls.
   The harness stages that actor at x6425/y302 just inside the previous
   annex. Continue east below the bridge, rise in the first open pocket,
   fly the upper hall, then descend at the far pocket. Return west below
   the bridge. Staging is for the harness only; the map delta makes no
   actor changes.
4. `CROSSOVER_FOOT=1` runs the short independent lower-interface Acrobat
   witness. It stages Acrobat at x6418/y314 on the existing upper end of
   Decant, and does not move the prior Drifter into the walking line.
   For the separate native scene capture set `CLASP_RENDER=1`,
   `CLASP_WIDE_CANDIDATE=1` and `CROSSOVER_STATIC=1`.

## Native evidence

Using the normal Workbench action gateway in Godot 4.7 / Rapier2D 0.35.2 on
DevRig, the Drifter followed ten measured marks without relocation during
the run. It reached x6510/y213 at the west rise, crossed to x6813/y207 on the
upper line, descended to x6813/y292, and rejoined the same prior-annex
approach at x6426/y302 on tick 1598. Six actors were present. The distinct
Acrobat witness crossed the lower interface to grounded x6551 at tick 84
and returned grounded past x6418 at tick 183 without a jump. The upper
line is not proof of Acrobat continuity, and the short lower outcome is
not a bound on the rest of the east deck. These were scripted native
actions, not human play.

The visual evidence is the actual native GTX 1650 SUPER Compatibility
scene at a normally readable inspection view. Only the frame hash,
source recipe and sanitized native traces are tracked.
