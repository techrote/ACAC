# Reforged Expedition

Six playable 1024×1024 material canvases: three second acts layered on existing foundations, plus three newly generated foundations. Automatic tunnel cuts were explicitly disabled on all three new GEN runs. The prior Reforged release remains intact. Playable saves and gameplay logs stay private; this directory records authoring previews and qualification summaries.

## Three extended routes

| Canvas | Change and native replay |
| --- | --- |
| [Gremlin Lift: Upper Relay](workshop-relay-06.png) | A new relay chamber and hand-authored connecting hatch preserve the parent below y=658. The full run passed eight ordered gates, held both slow docks for 18 ticks, and reached the upper berth at tick 3,075 before exact reset. The practice start also passed the annex. Straight thrust missed the route. [Upper chamber](workshop-relay-upper.png). |
| [Raptor Cut: Forked Freight](raptor-cut-freight-07.png) | The 4LY Trainer passed the original district, east transfer, upper Freight route to the western depot and lower Sump return. 24 waypoints and 6,011 native/Rapier ticks, then exact reset. Holding D stopped at Gate 1. Sump was tested in the return direction. [Fork detail](raptor-cut-freight-fork.png). |
| [Vespers Shift](cloister-vespers-08.png) | The original occupied cells and floor were preserved. The Acrobat still needs two jumps. After the shrine, ordinary pilot selection changes to the parked Dart, which clears the upper baffles. Both same-session handoff and reset-start passed; D-only missed the first-act finish. [Bell shaft](cloister-vespers-bell.png). |

## Three fresh foundations

All three used automatic_tunnels=false in the initial project parameters and compiled native recipe. An attested native preview matched the installed material plane over all 1,048,576 cells before authoring.

| Canvas | Untouched GEN | Authoring and native replay |
| --- | --- | --- |
| Moon Archive: Luna Relay | [Metabolist Spine](moon-archive-00-gen.png), seed 202612211 | [Route](moon-archive-01-layout.png) → [polish](moon-archive-02-polish.png) → [wayfinding](moon-archive-03-wayfinding.png). Hauler cleared seven waypoints, slowed at the cyan telescope berth, and restored. D-only stopped at the first barrier. |
| Floodglass Conservatory | [Suspended Arcology](floodglass-00-gen.png), seed 202612225 | [Deck](floodglass-01-layout.png) → [wide gap rejected](floodglass-02-wide-gap-rejected.png) → [trimmed crossing](floodglass-03-trimmed-crossing.png). The 42-cell receiver was too unforgiving; the 30-cell crossing let D+Space reach the collector in 279 ticks. D-only missed. All 5,891 water cells stayed in the basin on the successful route. |
| Greywatch Signal Observatory | [Rosework Gatehouse](greywatch-00-gen.png), seed 2026122087 | [Authored observatory](greywatch-01-layout.png). Vector Rush passed five ordered gates and held the cyan upper arrival envelope for 21 ticks at low speed, then reset. Straight thrust missed. The tested arrival envelope is not a skid-contact measurement or victory trigger. |

The tests used the ordinary Workbench named-load path, native material round-trip, and standard movement controls through simulated keyboard edges or the existing cardinal input tape. These are visual-finish sandbox routes, not levels with scripted victory screens.
