# Thermite feed and oil receiver: Metal baffle reference

Two editable 512x512 native Workbench canvases. The physical structures are deliberately aligned and unlettered; compare left to right. This is a repeatable reference for designing a burner-to-receiver assembly, or deciding where to put a separator above a vulnerable reservoir. The Metal baffle (material 28) is a tested part, not a claim of general heat insulation.

| Bay | RefractoryBaffle | BaffleWideDrop |
| --- | --- | --- |
| 1 | Starter Fire over Thermite Brick; 8-cell aperture | Same stock and starter; 46-cell aperture below the 44-cell stock span |
| 2 | Identical lit Thermite above solid Metal shelf | Same solid-baffle control |
| 3 | Starter Fire over inert Metal stock; 8-cell aperture under stock | Identical inert stock and starter with the 46-cell slot |
| 4 | Unlit Thermite above 8-cell aperture | Unlit Thermite above 46-cell aperture; add 144 Lava cells directly above the existing oil below the shelf |

Each receiver starts with 720 Oil cells, against the same Metal catch floor. In the narrow scene both lit Thermite bays produced Lava (60 and 58 occupied cells respectively), but no Lava or Fire was observed below either baffle, and all four receivers still had 720 Oil cells at every sample through t560. The stock visibly bridges the narrow slot; treat this as a negative for *this geometry*, not a magic 8-cell cutoff.

In the wide scene, the open Thermite bay showed 7 Lava cells below the shelf at t32 with zero downstream Fire, then 13 Lava and 4 Fire at t48. It still had 720 Oil at t128, fell to 52 at t208, and retained 18 at t416. The sealed lit Thermite and lit inert Metal controls each kept all 720 at every sample, with no sampled downstream Fire or Lava. The isolated direct-Lava positive had lower Fire by t8 and 30 Oil left at t416. Together these samples support a feed-through-lava explanation in this fixture; they do not rule out transient flame between snapshots or identify every pathway in Thermal Stock. Counts are material occupancy, not conserved mass or absolute temperature. Bay 3 is a same-shape starter-fire substitution control, not a bare aperture: solid stock still spans much of the opening.

For a map, start with intact trough and a grate wider than the stock if you deliberately want a self-feeding ignition cascade. Keep a truly solid Metal bulkhead and separate catch volume if adjacent oil needs to survive. Do not assume a small drain is a reliable lava connection. The result is a reference for compact assemblies, not a claim about connected rigid-body loads or player traversal.

## Reproduce

In either variant directory, run `python make.py` to create the 16-bit material-plane input and suite metadata. Run `Suite.gd` as a Godot script against the matching `Workbench-047a8d743f8f` native application project with `LIVING_ATLAS_ROOT` set to that variant directory and an isolated user profile. Headless uses an empty `LIVING_ATLAS_FRAMES`; additionally set it to an existing output folder for native Compatibility captures in a hidden desktop. The script installs the editable authored start by name, checks that it loads paused, steps/readbacks the native material plane, reloads the scene, and checks the entire 512x512 plane's reset hash plus the cropped readback. After the two runs, `python verify.py <narrow-run-dir> <wide-run-dir>` prints sanitized sample evidence with no user data or screenshots in Git.
