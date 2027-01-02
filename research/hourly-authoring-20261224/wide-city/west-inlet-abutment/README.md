# West inlet: recessed deck abutment

The old dry steel deck reads as a floating span where it leaves the western pier. This rear-layer recipe gives it one tapered return, attached at the pier's actual eastern face, x4382. The slate field and reinforced-concrete edge occupy 837 cells under the deck, not the walkable surface. Nothing is added across the overhead gap.

Recreate the west owner from the **pinned west-inlet snapshot**, not a newer Triage or East Service export:

```sh
python stage.py <input-directory> <new-candidate-directory>
python stage.py <input-directory> <new-control-directory> --control
```

Mount the generated 512×512 rear owner at world offset (4096, 0). The files differ only in Background rectangles; the stage script does not copy or edit the foreground. It checks four input hashes and that the original foreground is empty over the intended return before writing anything. The reconstructed control and mounted outputs reproduce both archived bytes exactly. A later Wide City Play snapshot was refused rather than silently assuming the same geometry.

An archived native DevRig comparison at tick 0 used the same six actors, matching camera transform and identical original Play. The return visibly joins the deck at both views. Within the projected abutment crop, the approach and close decorated pairs changed 5,504 and 14,868 pixels respectively, versus 16 and zero for Play-only. The small approach difference and wider off-crop variation rule out a full-frame equivalence claim. This is a rear-art candidate, not a new collision surface. No walking, boat, or water-physics behavior was tested here. Nothing was installed in the live map; native images and project inputs are not included.
