# Drifter berth: mounted cue in the native Workbench

The pair uses the pinned 8192×512 Wide City Play plane with the same six-actor fixture and paused Workbench view. Both posts visibly meet the existing y319 deck. They frame the Drifter without adding collision. The low-contrast stripe reads as part of the wall at this zoom; don't rely on it alone for a parking instruction.

The 435×300 berth crop changed in **22,248** pixels with decoration enabled and **0** in Play-only mode. This is pixel equality inside the stated crop, not identity of the PNG files, full framebuffer, runtime motion, or actual touchdown. The fixture positions Acrobat #4 at (5551,300) and Drifter #5 at (5590,300) in both arms; these are not changes to the accepted map. The isolated Godot Compatibility runs both logged the pinned Play SHA and exited normally. No scene or capture is published here.

## Reproduce with the preserved private Wide City source

1. Use the original room band and material plane with the matching archived native runtime. Run `stage_berth.py` to generate a separate candidate room band. Keep the East Service tile identical.
2. Mount the stock or candidate band against the same pinned Play and six actors. Pause; select pilot #4 but use free camera. In Workbench Studio (1440×900), set the view rectangle origin to (5536,279) with coverage 112×70. Capture after five drawn frames. Isolate Play, wait five frames, and capture again. Use the filenames in the JSON receipt for each arm.
3. Run `compare_berth_frames.ps1 -Stock <stock frame folder> -Candidate <candidate frame folder>`. As a negative control, passing the stock folder to both parameters must fail. Expect a nonzero decorated delta, and exact comparison inside the Play-only ROI.
