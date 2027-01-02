# Filter Service Undercroft

At Filter Gantry, jump the amber trench as before for the control deck, or keep walking west and drop into it. The catch floor now leads beneath the west deck to a lower service room with its own landing, pipes and inspection bench. Turn back to reach the trench floor. This lower branch is a service spur: the return tested here ends in the pit, not back on the upper east approach.

Start with Acrobat #4 at the Basin Transfer approach (3242,282). A or Left walks west through Intake Overlook and Pressure Gallery. For the lower route use no jump and keep left after the drop. Use D or Right to turn back. For the upper route hold the direction and jump at each amber lip.

Use the pinned 8192x512 Workbench and parent inputs documented by Filter Gantry. Set WIDE_FILTER_GANTRY to the exact parent gantry.json and WIDE_UNDERCROFT to undercroft.json. This recipe checks the parent digest before touching Play. Use roundtrip.gd from this directory with the same launch environment as Filter Gantry: WIDE_LOWER_ROUTE=1 and WIDE_NO_JUMP=1 run the lower route; omit both to check the upper crossing. WIDE_UNDERCROFT_OFF=1 suppresses only this overlay. Use the existing six-actor cast, camera, and original physical movement.

This is an editable recipe and evidence, not a replacement world file. No native or renderer changes.
