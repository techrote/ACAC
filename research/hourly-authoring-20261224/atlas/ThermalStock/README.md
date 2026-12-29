# Thermal Stock

Four unlettered bays compare two heat-fed stock pathways: Thermite Brick (116) and Wax Block (125), each with a matched unlit bay. Every bay starts with 308 stock and 440 Oil cells. In the lit bays there are 352 touching Fire cells at tick zero. The receiving oil sits directly below the stock.

Thermite is the lava-producing option in this geometry: 62 Lava cells at t64, 216 at t128 and 322 at t416. The oil below it stayed at 440 through t128, then dropped to 78 by t416. Wax produced zero Lava at every sampled tick. Its bay instead reached 579 Oil cells at t128 before dropping to 28 by t416. Unlit bays held exactly 308 stock/440 Oil at every sample, with no Lava, Fire or Smoke. These are occupied-cell samples, not conserved mass or thermal calibration; the geometry alone does not isolate whether the late oil ignition was caused by lava or direct flame.

Run python make.py to generate the editable material plane and setup input. Open ThermalStock in the pinned native Classic Workbench and step it; recreate either lit/unlit pair by painting or clearing the matching starter strip at y277-284. Compare t64/t128/t416, then reload the original name. Suite.gd tests the ordinary Workbench load, native step/readback and byte-exact full 512x512 reset; verify.py independently compares the headless receipts and native capture run. Raw images, planes and user saves are not included.

A practical map use is to stage a compact heat-fed lava receiver versus a wax-fed fuel flare with the same lower receiver. Next: add a refractory separator to independently distinguish direct flame from heated stock in the oil catch tray.

Automated replay: set LIVING_ATLAS_ROOT to this fixture directory. For the headless run leave LIVING_ATLAS_FRAMES empty; for the graphical Classic run set it to an isolated Render directory. Launch the pinned project with --script pointing to Suite.gd and compare the generated receipts from this fixture directory with python verify.py.
