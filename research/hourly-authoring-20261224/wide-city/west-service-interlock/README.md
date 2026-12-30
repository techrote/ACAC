# West Service Interlock

A reversible dry access shutter just beyond the existing western deck, adjoining its floor at x658. It is for engineering access, not another water-trap exhibit. Existing authored actors and their start positions are unchanged. No new routes were authored or replayed.

In the pinned Workbench, open Water / Equipment and operate **Valve 1**, or press **V** with the play view focused. Run the simulation. The shutter retracts out of a 2 x 22 steel-framed aperture, and the same control closes it again. No brush, actor move, fluid, or bespoke script is required for normal operation. Stand clear before closing. The profile saves the initially closed mechanical installation, not the transient open state.

Rebuild only from the exact Witness Sump Play plane: `python apply-delta.py witness-sump.u16 delta.json west-service-interlock.u16`. Use a fresh destination file and add the single root property in `setup-insertion.json` to the same authored setup, refusing if an equipment block is already present. The recipe does not move or add actors and has no material edits outside the stated guard. No raw map, native binary, or visual capture is included.

Compatibility: this receipt is for the pinned native Godot 4.7 ArchiveProject and its Classic runner on DevRig, not current main. The pinned stock Valve schema refuses absolute x > 2048, hence the west-deck placement rather than the original Fairwater proposal. The separate Glass Scorer trial at Fairwater never received cellular admission; it was not adopted. The local proof concerns the gate and frame, not piloted traversal, actor contact with a closing gate, or a new player ability.
