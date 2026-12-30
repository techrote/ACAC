# Fairwater Witness Sump

The west inspection gantry now has a small live inspection rig against its back wall: a raised sealed test reservoir, a recessed sacrificial plug, a wide catch tray with a raised splash lip, and a column taking the tray down to the existing building. The tray is meant to keep this local rather than drain through city systems. The original docking approach, previous floor and all six authored actors are unchanged.

Use an Erase brush with a 9-pixel disc centred at (7925, 213) on the recessed plug, then run and watch the catch tray fill. Restore start reinstates the sealed tank. This is a material-editing interaction, not a pilot switch, a newly traversed flight route, or a new actor ability.

Apply the bounded U16 delta to the exact previous West Inspection Gantry Play plane: `python apply-delta.py inspection-gantry.u16 delta.json witness-sump.u16`. The rectangle recipe is included so the additions can be restyled or moved in an isolated Workbench copy, independently of the rest of the map. The delta refuses a wrong parent, overlap with existing materials, or water outside the designated reservoir. No raw map, runtime, or capture is included.

Native headless proof: initial 216 water cells in the reservoir, zero in the lower tray. No flow after 64 untouched ticks. With the live plug erased, the lower tray measured 222 water cells and the upper region 17 after 96 ticks; these are occupied-cell samples, not conserved fluid volume measurements. Restore start matched the entire sampled patch exactly. See evidence.json for scoped proof and any companion native capture metadata.
