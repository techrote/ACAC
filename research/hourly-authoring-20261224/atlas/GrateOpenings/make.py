"""Compare material choice with actual openings in a CyberSand divider."""
from array import array
from pathlib import Path
import hashlib, json, sys

out = Path(sys.argv[1])
specs = []
for name, material in (("Chainlink", 67), ("SteelPipe", 68)):
    for slots in (False, True):
        label = name + ("Slotted" if slots else "Solid")
        a = array("H", [0]) * (512 * 512)
        def rect(x, y, w, h, mat):
            for j in range(y, y+h):
                a[j*512+x:j*512+x+w] = array("H", [mat]) * w
        rect(32, 35, 4, 66, 28)
        rect(194, 35, 4, 66, 28)
        rect(32, 97, 166, 4, 28)
        rect(102, 35, 5, 62, material)
        if slots:
            rect(102, 82, 5, 5, 0)
            rect(102, 91, 5, 6, 0)
        rect(66, 77, 32, 16, 3)
        if sys.byteorder != "little":
            a.byteswap()
        raw = a.tobytes()
        file = label + ".u16"
        (out / file).write_bytes(raw)
        specs.append(dict(label=label, file=file, material=material,
                          reference_count=255 if slots else 310, count_water=512,
                          sha256=hashlib.sha256(raw).hexdigest()))
(out / "suite.json").write_text(json.dumps(specs, indent=2) + "\n", encoding="utf-8")
