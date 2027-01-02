# Foundry air return

An optional westbound Drifter route above the existing eastbound foot
gallery. The east maintenance deck lifts into an upper gantry, passes a
low transfer beam and a raised machine plinth, and leads to a recessed
west service bay. The changes are in Play material geometry: actual bay
shelves, clearance, and overhead structure, not just markers. All material
bytes at y301 and below are identical to the Foundry Service Passage
parent. Six actors remain. In this variant, Drifter #5 starts at the east
flight bay; the older setup and its staged berth remain available separately.

Regenerate with make.py using the pinned wide Play plane and generated
Foundry Service Passage parent. Use the existing archived Wide Workbench
adapter and set SUTURE_DECK_RECIPE to the generated service.json. The
manual adapter (SUTURE_MANUAL=1) selects the Drifter; ordinary directional
input can take it left, below the transfer beam, and down into the west bay.
The scripted run uses the same normal action gateway. It neither writes
poses nor switches actors midway.

Actual westbound completion: Drifter #5 traversed eight ordered marks from
x6611 to x6030, finishing in the west pocket at about seven cells/second.
DevRig native and Compatibility finished at t939 and t941 respectively.
This proves a slow arrival in the bay, not touchdown, physical actor
transfer or a human playtest. The same candidate's native Acrobat #4
walked east to grounded x6658 at t452; westbound on-foot was not fixed.
The accepted baseline, older saves and live previews were not replaced.
