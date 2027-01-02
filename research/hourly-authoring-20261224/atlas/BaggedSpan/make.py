from array import array
from pathlib import Path
import hashlib, json, sys

out = Path(sys.argv[1])
specs = []
for label, material in (("LooseSand", 2), ("Sandbag", 110), ("Gabion", 112), ("Wall", 1)):
    a = array("H", [0]) * (512 * 512)
    def rect(x, y, w, h, mat):
        for j in range(y, y+h):
            a[j*512+x:j*512+x+w] = array("H", [mat]) * w
    rect(52, 50, 6, 45, 28)
    rect(132, 50, 6, 45, 28)
    rect(39, 95, 114, 5, 28)
    rect(52, 44, 86, 6, material)
    if sys.byteorder != "little":
        a.byteswap()
    raw = a.tobytes()
    file = label + ".u16"
    (out / file).write_bytes(raw)
    specs.append(dict(label=label, file=file, material=material,
                      reference_count=516, count_water=0,
                      sha256=hashlib.sha256(raw).hexdigest()))
(out / "suite.json").write_text(json.dumps(specs, indent=2) + "\n", encoding="utf-8")
