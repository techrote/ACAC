"""Eight matched water/cold pockets; generate the little-endian material planes."""
from array import array
from pathlib import Path
import hashlib, json, sys

out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
rows = []
for name, material in [('Quicklime',108), ('Chalk',99), ('RockSalt',106), ('Wall',1)]:
    for wet in (False, True):
        a = array('H', [0]) * (512 * 512)
        def box(x, y, w, h, m):
            for j in range(y, y+h):
                a[j*512+x:j*512+x+w] = array('H', [m])*w
        box(30, 52, 3, 38, 28)
        box(110, 52, 3, 38, 28)
        box(30, 90, 83, 4, 28)
        if wet:
            box(33, 72, 77, 18, 3)
        box(63, 63, 16, 18, material)
        raw = a.tobytes()
        if sys.byteorder != 'little':
            a.byteswap()
            raw = a.tobytes()
        label = name + ('Wet' if wet else 'Dry')
        rows.append(dict(label=label, material=material, count_water=(77*18-16*9 if wet else 0),
                         reference_count=288, file=label+'.u16', sha256=hashlib.sha256(raw).hexdigest()))
        (out/(label+'.u16')).write_bytes(raw)
(out/'suite.json').write_text(json.dumps(rows, indent=2)+'\n', encoding='utf-8')
