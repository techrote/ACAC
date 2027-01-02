# Root Lining

An editable, four-bay CyberSand Workbench reference: undisturbed, open cut, Packed Earth refill, and Plain Wall refill. The only claim is the in-game material response on the pinned runtime.

1. Generate the 512 x 512 fixture with python make.py and load it as RootLining in the native Workbench. Suite.gd installs and replays the named canvas.
2. At t32, before any edit, all four bays have a four-neighbor Myco connection through the five-column witness corridor. Pause and erase x195-197, x317-319 and x439-441 at y284-305.
3. At t128 refill x317-319 with Packed Earth (56) and x439-441 with Plain Wall (1); leave the second trench open. At t256 compare the two repairs to identical initial geometry and the undisturbed reference.
4. Reload the named start. The two replay modes verified the exact whole material-plane reset.

At t256 the original and soil-refilled paths are connected; the open and Wall-lined paths are not. The Wall retained all 66 cells, the open trench trapped 60 Dust cells, and Myco remained alive on both outer flanks of both isolated paths. This is not sterilization, a claim of physical support, or a guarantee after t256. A practical application is a planter with a solid service partition and a deliberately repairable soil-side seam.

For automated replay, point LIVING_ATLAS_ROOT at this fixture; leave LIVING_ATLAS_FRAMES blank for headless, then point it at a private Render subfolder for an isolated Compatibility-rendered run. Launch the pinned project with --script pointing to Suite.gd. From the fixture directory, python verify.py compares the two native material receipts, exact reset and frame identities. Its graphics identity check is pinned to the DevRig evidence; change that check only when independently qualifying another adapter. The included verification is sanitized; raw frames, generated planes, and private user saves are not published.
