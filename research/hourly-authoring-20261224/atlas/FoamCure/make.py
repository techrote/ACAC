"""Generate matched Reactive Foam cure fixtures (no engine changes)."""
from array import array
from pathlib import Path
import hashlib, json, sys

out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
cases = []
for label, wet, seed in [('DryFoam', False, True), ('WetFoam', True, True), ('WetBlank', True, False)]:
    cells = array('H', [0]) * (512 * 512)
    def fill(x,y,w,h,m):
        for j in range(y,y+h):
            cells[j*512+x:j*512+x+w] = array('H',[m])*w
    fill(37,46,3,48,28)
    fill(108,46,3,48,28)
    fill(37,91,74,3,28)
    if wet:
        fill(40,83,68,8,3)
    if seed:
        for x in (57, 72, 87):
            fill(x,82,1,1,163)
    if sys.byteorder != 'little':
        cells.byteswap()
    raw = cells.tobytes()
    fn = label + '.u16'
    (out/fn).write_bytes(raw)
    cases.append(dict(label=label,material=163,reference_count=3 if seed else 0,
                      count_water=544 if wet else 0,file=fn,sha256=hashlib.sha256(raw).hexdigest()))
(out/'suite.json').write_text(json.dumps(cases,indent=2)+'\n',encoding='utf-8')

