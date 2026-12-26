# Narrow-chute witness: Mercury versus Water

Four matched 512×512 Workbench pockets load the same 384-cell specimen over an 11-cell aperture. Only the specimen ID changes: Mercury (33), Water (3), Stone (13) or Wall (1). The receiving chamber is the interior below the aperture, starting at y=64.

| Specimen | Receiver occupied cells at ticks 0 / 8 / 32 / 96 | In original rectangle at tick 96 |
|---|---|---:|
| Mercury | 0 / 0 / 148 / 239 | 0 |
| Water | 0 / 156 / 254 / 386 | 0 |
| Stone | 0 / 0 / 0 / 0 | 166 |
| Wall | 0 / 0 / 0 / 0 | 384 |

In the captured sequence Water pools early and flattens across the floor; Mercury forms a silver hanging strand and then a still-growing mound. Stone reshapes above the opening but never enters the receiver in the sampled run. Wall does not move. Use this pocket to compare onset and visual flow, not to infer mass or a general drain rate. Under Wave Flow the number of occupied Water cells can exceed the initial 384 painted cells; it is not liquid volume. No chemical mixing or temperature changes were tested.

Generate scratch starts with `python make.py <output-dir>`. Set `LIVING_ATLAS_ROOT` to that directory and run `Suite.gd` with the pinned Workbench in an isolated profile. Run once headless with `LIVING_ATLAS_FRAMES` empty, then in Compatibility mode with that variable set to an existing `<output-dir>/Render`. Retain the renderer log there as `native-render.log`. Run `python verify.py <output-dir> <summary.json>` on the pinned GTX 1650 SUPER setup to compare all crop samples and full-plane resets across the two runs. No raw planes or captures are committed.
