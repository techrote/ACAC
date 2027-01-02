# Coal-fed thawing: a downstream stock handoff

Pinned native Windows baseline: source 99a6e61cbfdb48e1791b1c85b5880beddc2a4b4b; native DLL SHA-256 2ec0125d1b861655e391c9e75f7edeebac981959dd9e56a5ebb9123f2e6d0447. This is not a claim about newer CyberSand builds.

## Build and procedure

An isolated 512x512 editable native Workbench experiment extends the previous Steel Release rig with three floor-independent matched furnace modules. Generate the initial baseline with `make.py`. Launch `Suite.gd` within the pinned Godot project using the existing native Atlas harness. The script saves and reopens the baseline, uses genuine native simulation ticks and captures, and performs the complete material reset at the end. No engine changes.

The upper stage is the previously verified asset: hot Bloom Steel forms plate; t160 erase 200 ordered cells to cut and release coal through its existing genuine sieve apparatus. At t480 the native capture identifies precisely 479 coal cells in the left catch. **The transfer is manual and metered**, not a self-powered conveyor or an autonomous domino sequence: use a native operation to erase the 479 actual stock coordinates, use another operation to fill the lower left furnace with 240 cells and the lower right with 239, and add one Fire cell to the left and one to the empty middle. The exhausted, empty middle and unlit coal right distinguish feedstock from ignition. Each furnace starts with 128 Ice cells.

The lower furnace is a new practical use of recovered material: coal sustains heat sufficiently to thaw overhead ice and generate water and transient steam, while the same seed without coal fails. The fire-only negative and unignited coal negative keep 128 Ice cells and no Water/Steam. At t600 lit coal has 122 Ice, 28 Water and one Steam cell. At t1000 it has 123 Ice and 57 Water. The count of water cells is not a conserved mass measurement because this baseline uses Water WaveFlow carrier. The lit heap still has 240 Coal cells and no Dust at t1000; do not claim coal consumption/ash production. Meltwater may have quenched the heap (consistent with its kernel), but a separate dry control is needed to prove that explanation. The ice geometry has visible localized thawing on Classic capture.

## Negative learning and next step

An initially attempted GlowPlug/ShatterPanel receiver is unsuitable without a depletion/arming control: GlowPlug initializes with twelve free charges, so all three panel controls fractured before recovered stock arrived. The initial failure was rejected. A separate powder sieve directly under the drained hot stock also complicated coal delivery. Native Workbench exact coordinate batches require unique row-major order, so split the stock transfer into sorted erase, sorted place, and equal seed operations.

For the next stage, route the actual melted water out of the lower furnace to trigger a matched wet-only process without cooling the fuel, or compare the current wet return against an isolated dry hearth. This is a measured proof rig, not a decorated playable map; keep it separate from prior atlas recipes and the original 197-entry ledger.

The local graphical frames are native Classic/Compatibility, not rendered by a donor model. Public evidence includes only script, derived material-count receipts and frame hashes; no raw planes/screenshots.
