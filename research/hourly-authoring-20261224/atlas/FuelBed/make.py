from pathlib import Path
from struct import pack
import hashlib, json, sys

out = Path(sys.argv[1])
specs = []
for name, material in (("Coal",27),("CharredTimber",90),("Oil",16),("Wall",1)):
    for hot in (False,True):
        buf = bytearray(512*512*2)
        def rect(x,y,w,h,mid):
            for yy in range(y,y+h):
                i=2*(yy*512+x)
                buf[i:i+2*w]=pack('<H',mid)*w
        # Keep the specimen distinct from the enclosing rock (28).
        rect(46,38,3,54,28)
        rect(102,38,3,54,28)
        rect(46,89,59,3,28)
        rect(58,72,32,12,material)
        if hot:
            rect(58,67,32,5,6)
        label=name+("Fire" if hot else "Cold")
        file=label+".u16"
        (out/file).write_bytes(buf)
        specs.append(dict(label=label,file=file,material=material,
                          reference_count=384,count_water=0,
                          sha256=hashlib.sha256(buf).hexdigest()))
(out/"suite.json").write_text(json.dumps(specs,indent=2)+"\n",encoding="utf-8")
