"""Four matched dry CyberSand seed pockets; no engine or material changes."""
from array import array
from pathlib import Path
import hashlib, json, sys

out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
cases = []
for label, specimen, barrier in [('SeedContact',19,False), ('SeedBarrier',19,True), ('NoSeed',None,False), ('PlantReference',11,False)]:
    cells = array('H', [0]) * (512 * 512)
    def fill(x,y,w,h,m):
        for j in range(y,y+h):
            cells[j*512+x:j*512+x+w] = array('H',[m])*w
    fill(30,56,3,37,28)
    fill(110,56,3,37,28)
    fill(30,90,83,4,28)
    fill(33,76,77,14,2)
    if barrier:
        fill(33,75,77,1,1)
    if specimen is not None:
        for x in (47,62,77,92):
            fill(x,74,1,1,specimen)
    if sys.byteorder != 'little':
        cells.byteswap()
    raw = cells.tobytes()
    filename = label + '.u16'
    (out/filename).write_bytes(raw)
    cases.append(dict(label=label, material=specimen or 19, reference_count=4 if specimen is not None else 0,
                      count_water=0, file=filename, sha256=hashlib.sha256(raw).hexdigest()))
(out/'suite.json').write_text(json.dumps(cases, indent=2)+'\n', encoding='utf-8')
