# Oil Fire to Smoke Plenum

A reproducible four-bay Workbench fixture for deciding whether to vent an oil fire into an upper service void or isolate it with a continuous bulkhead. The four samples are ordinary editable material planes: no actor, route or project-engine changes.

| Bay left to right | Ignition | Metal shelf | Upper catch pan |
| --- | --- | --- | --- |
| 1 | identical 336-cell Fire starter over 680 Oil cells | 27-cell opening | dry |
| 2 | identical starter and oil | same opening | 360 Water cells |
| 3 | identical starter and oil | continuous Metal | 360 Water cells |
| 4 | no starter, same oil | same opening | 360 Water cells |

At t96 the dry and wet open bays had 7 and 4 smoke cells above the shelf, versus zero in the sealed and unlit controls. At t416 the open bays had 487 and 508, and both controls still registered zero. The sealed **lit** bay still had 659 smoke cells in total at t416, all below the shelf in the sampled frame. Fire also crossed the open shelves: 119 dry and 114 wet cells above the shelf at t208, versus zero in both controls. The unlit bay retained all 680 Oil throughout.

Each wet control retained 360 Water in every capture, with no counted Steam and no smoke seen in the measured catch-pan region. This fixture **does not demonstrate a water scrubber**: it isolates venting geometry and shows a water pan off the sampled smoke path did not prevent smoke crossing the shelf. It does not prove absence of transient sparks between samples, chemical filtering, hearing/visibility damage, precision gas mass, or an ideal vent width.

For authoring, separate the decision to vent the firebox from the decision to protect a bay. A wet pan off the plume path isn't a substitute for the continuous bulkhead. Reposition the receiver if testing water interaction; use the dry geometry, sealed ignition and unlit starts side by side.

Run 'python make.py' to generate the editable start plane and suite metadata. Test 'Suite.gd' against the matching Workbench-047a8d743f8f native application, with an isolated writable Godot profile and 'LIVING_ATLAS_ROOT' set to this suite directory. Use an empty 'LIVING_ATLAS_FRAMES' for headless or a real output folder for the native Compatibility renderer used in this check. The fixture confirms initial/readback/reset identity and records exact ticks/material occupancy. The compare script emits a sanitized verification record; it excludes local paths and screenshots.

