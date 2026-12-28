# Fairwater East Pump Gallery

This editable native Play extension starts from the exact Fairwater Terminal plane and adds a three-step descent from its existing east drop, a dry inspection deck over the secondary catch sump, and a physical below-water transfer window. The approach, basin charge and previous boat/upper routes remain in the input plane. Work is confined to x7555–7935, y255–488; 18,255 Play cells differ. The recipe does not replace rear layers or change the six-actor roster.

## Reproduce and operate

Apply `make.py <original-wide-play.u16> <exact-fairwater-recipe.json> <out-recipe.json>`. The Fairwater recipe is the output of the earlier [East Fairwater Terminal](../east-fairwater-terminal/) generator. Both the original Play and reconstructed predecessor are hashed before application, and both exact previous Water charge and retained eastern divider are checked before release. The source recipe reconstructs the larger native plane without raw canvas files in Git.

From the Fairwater deck, take the stepped service drop and follow the lower inspection deck east. On return the same Acrobat can climb the steep steps with short grounded jumps. The stock remains dry below the deck in the east catch basin until the operator opens the marked-by-geometry divider at x7593–7598, y414–441. In paused Workbench, erase only that exact 6 × 28 rectangle, leaving the bottom, both sidewall portions and dry deck. Step or resume to observe the catch fill. This is a manual Workbench actuation, not an in-world automated lever, and not a tested boat handoff.

`roundtrip.gd` uses the pinned earlier Wide Workbench world with the same original planes and source recipe. Native normal-input witness starts the existing Acrobat at the immediately preceding Fairwater footing x7510/y314, travels to grounded x7865.40/y360.62 at t206, and returns to x7509.13/y316.25 at t553 with seven short recovery jumps. It makes no further repositioning and is automated input evidence, not a human playthrough or validation of the rest of the original map.

A separate hidden Classic witness holds 90 native steps: all 168 divider cells remain intact and the secondary sump stays dry. Paused release removes those 168 cells with no immediate Water entering the catch. By t265, 2,134 occupied Water cells in the east catch and visible falling water establish the distinct movement across the opened divider. Counts are visible occupancy, not mass or steady-state throughput. Evidence stores the two exact frame hashes, not screenshots.
