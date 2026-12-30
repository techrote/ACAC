# Meltwater casting: recovered coal to a downstream cured product

Pinned native Windows baseline: source 99a6e61cbfdb48e1791b1c85b5880beddc2a4b4b; native DLL SHA-256 2ec0125d1b861655e391c9e75f7edeebac981959dd9e56a5ebb9123f2e6d0447. This is not a claim about newer engine builds. This is a material reference rather than a finished gameplay map.

## Native implementation and reproduction

Generate the editable 512x512 three-bay start using make.py. Run Suite.gd inside the pinned Godot Workbench project with the existing isolated native Atlas harness. Native save/reopen, exact ticks, actual native framebuffer and whole-material-plane reset are part of the exercise. The initial Play SHA is 1afea15c9ee435daae74d6943beb2044b19dec165388ba7bd2d0ae7b5185452e.

The upper stage retains the Steel Release and Coal Igniter sequence. Bloom Steel forms steel in hot coal-fed bays; at t160 the operator cuts 200 ordered cells in the existing plate/drain rig. At t480 a native material capture finds precisely 479 Coal cells in the left catch. The transfer is explicitly manual and metered: erase these exact stock coordinates, place 240 Coal in the first lower furnace and 239 in the third, and add a Fire seed in the first and empty middle furnace. Three equal 128-cell Ice charges and 136-cell beds of Hydraulic Lime are built into the initial setup.

The new lower furnace geometry leaves drainage slots at both edges of the coal seat. A lined lower receiver with native Hydraulic Lime (254) catches the actual meltwater. In the simulation, Hydraulic Lime converts to Concrete (31) when touching Water. No material is manually added to the lower receiver after the initial save, and no scripts paint the result. All three bays have identical drain/receiver geometry.

The left furnace sustains ignition sufficiently to thaw some overhead Ice; the water passes below the hearth floor and cures the bed. At t600: 37 Water cells (12 below the hearth), 1 Steam, 122 Ice, 6 Concrete and 130 remaining Lime. At t760: 42 Water (13 below), 123 Ice, 11 Concrete. At t1300: 39 Water (13 below), 123 Ice, 12 Concrete and 124 remaining Lime. Both no-coal-fire and coal-without-fire controls hold all 136 Lime, zero Concrete, zero Water at every measured tick. The 136 combined product/feed cells remain constant in each bay. Both native execution modes exactly agree at all eleven sampled material captures and reset hash 884ebc0e6bc77f533f682df26fa916c5a54959e1c4301a15fc7b9ac950514752.

## Limits and next experiment

The drainage slots are not a selective separator: both coal-fed bays leak some solid granules into the lower receiver (12 left and 11 unlit by t1300), but the dry coal leakage does not itself cure the Lime. All 240 and 239 furnace Coal cells remain present, counting the lower leaked grains. Do not claim that this layout prevents fuel quench, consumes coal, transports only liquid or cures the whole bed. The stock source and transfer are finite. Occupied Water cells are not a conserved water-mass measure under WaveFlow (FreeMass carrier). The Classic captures show local runoff and a dark-cured patch of the pale bed; the full-rig view is not a large-scale visual quality claim.

A useful next experiment is a tighter liquid-only side channel or physically gated feed to a substantially narrower receiver, preferably proving a second useful water-driven material transformation without duplicating the existing Concrete outcome. If distinguishing quench causality, use an otherwise matched blocked return vs an isolated dry hearth. Preserve the original 197-entry Atlas ledger and existing supplemental 208/268 evidence; this is additional mechanism evidence for 254/31, not a new-material admission.

The six real Classic/Compatibility frames were visually inspected in representative active and final states. This dispatch has no Vulkan or route qualification. Publish only script, derived material counts and framebuffer hashes; no private paths, raw planes or screenshot pixels.
