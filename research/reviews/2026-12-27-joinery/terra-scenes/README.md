# Terra Joinery scene review

All 480 source IDs are accounted for. Visual decisions use exact native Godot Classic Workbench captures. The nine technical holds have no visual ratings. Source reply, material plane, and capture digests are kept separate in the ledgers.

| Family | Native visual | Picks | Situational | Visual holds | Technical holds |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Volcano](volcano.csv) | 155 | 125 | 29 | 1 | 5 |
| [Bunker](bunker.csv) | 156 | 115 | 39 | 2 | 4 |
| [Tower](tower.csv) | 160 | 131 | 29 | 0 | 0 |
| **Total** | **471** | **371** | **97** | **3** | **9** |

**Prescribed edge fit, independent of taste:** both edges met contract in 264/297 horizontal shells, 47/116 vertical transitions, and 31/35 near-wall inserts. All 23 rendered distant bitmap donors had no prescribed seam. Vertical failures were not just clutter: across 232 planned vertical edge openings in the rendered set, 72 lacked the full six-cell floor row and 49 contained blocking material. These categories can overlap. In the CSV, `L@124:0/24/18` means left floor y=124, zero filled opening cells, 24 supported cells in the four-row lip (six on vertical briefs, which only specify a floor row), and 18 supported cells along the inward floor strip. The openings themselves are 27 high by six deep. Report no route or collision claim from this measurement.

## Three first assembly candidates

The IDs below are all visual picks, joined left to right without flipping or shifting vertically. The middle IDs are from the [separate connector batch](../terra-connectors/visual-review-and-holds.csv). These are exact facing-edge matches, not assembled or playtested maps.

| Family | Left room → connector → right room | x origins; all y=0 | First / second floor y |
| --- | --- | --- | --- |
| Volcano | `joinery-1227-terra-0089` → `joinery-connect-1227-terra-0016` → `joinery-1227-terra-0072` | 0, 192, 320 | 124 / 172 |
| Bunker | `joinery-1227-terra-0102` → `joinery-connect-1227-terra-0037` → `joinery-1227-terra-0103` | 0, 256, 448 | 172 / 108 |
| Tower | `joinery-1227-terra-0202` → `joinery-connect-1227-terra-0059` → `joinery-1227-terra-0203` | 0, 256, 448 | 172 / 108 |

Volcano 0072's outward right edge has five occupied cells in the opening; stop the assembly there or repair it before joining onward. Volcano 0426 is a distant bitmap candidate, not a collision seam. Bunker 0147 is a strong alternate crane hall with both prescribed ports. Tower 0411 is a particularly legible deep shaft with both prescribed ports; Tower 0464 is a separate quiet skyline donor.

For the next vertical batch, seed or protect **both the blank doorway and its supported landing** as paired geometry. Let the model design the visible structure around them instead of asking it to hit the floor height by prose alone. Keep visual merit and placement eligibility separate.
