from array import array
from pathlib import Path
import hashlib, json, sys

out = Path(sys.argv[1])
specs = []
for name, material in (("FuelGas",132),("Vapour",133)):
    for vent in (False, True):
        a = array("H",[0]) * (512*512)
        def rect(x,y,w,h,mid):
            for yy in range(y,y+h):
                a[yy*512+x:yy*512+x+w] = array("H",[mid]) * w
        rect(76,42,4,53,28)
        rect(144,42,4,53,28)
        rect(80,91,64,4,28)
        rect(80,42,64,4,28)
        if vent:
            rect(104,42,16,4,0)
        rect(98,64,28,12,material)
        if sys.byteorder != "little":
            a.byteswap()
        raw = a.tobytes()
        label = name + ("Open" if vent else "Sealed")
        file = label + ".u16"
        (out/file).write_bytes(raw)
        specs.append(dict(label=label,file=file,material=material,
            reference_count=336,count_water=0,sha256=hashlib.sha256(raw).hexdigest()))
(out/"suite.json").write_text(json.dumps(specs,indent=2)+"\n",encoding="utf-8")
