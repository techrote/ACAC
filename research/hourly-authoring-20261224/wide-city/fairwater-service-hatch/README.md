# Fairwater connected service district

This source-only checkpoint continues the exact admitted `fairwater-through-gallery` candidate at Play SHA-256 `012f2e2a7b23e2cdc7b511a3dd6dfd866d2cb18395c802816a33f75005b69072`. No raw map, capture, runtime, private profile, or live release is included.

Six ordered, range- and material-guarded edits add West Intake, Metering Return, Lower Stair, the sealed Catch Bay, a walkable Inspection Deck and a Service Hatch giving the upper utility corridor a real local connection to the lower deck. All six actor definitions are unchanged in the authored Workbench save. The first five steps are new placements only. The final hatch removes 224 cells of material 62 and 160 of material 58; all removals and frame placements are scoped to a 38 by 21 box. The only new water is the Catch Bay's 28 by 13 starting reservoir. Existing water is unchanged.

Apply to the exact little-endian uint16 Play plane produced by the existing Through Gallery source: `python apply-cumulative.py through-gallery.u16 cumulative-fairwater-delta.json fairwater-service-hatch.u16`. The independent materializer refuses a different parent, out-of-box operation, invalid initial value, duplicate write or mismatched intermediate/final SHA. Verified locally from the exact Through Gallery plane through every stage to `267aca84edd92fd1580eee6eda650c4eea9ae0eb9a1aef621bc528a443d4558c`.

Pinned Godot 4.7 / GTX 1650 SUPER Classic and native headless match on the changed crossing: test-staged stock Acrobat on the existing upper corridor, ordinary move inputs, open aperture at tick 44, grounded on the lower inspection stair at tick 78. Save/reopen retains the reservoir, its plug and the deck. The earlier paired Catch Bay control confirmed visible flow from only removing its 30-cell plug, not a pilot-actuated valve. No whole-level replay, reverse passage, jump-over-hatch certification or human play. See `evidence.json` for the final source and witness identity.

