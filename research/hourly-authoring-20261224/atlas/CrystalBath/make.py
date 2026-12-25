"""WorkBench crystal conversion pocket: matched material and no-feed controls."""
from array import array
from pathlib import Path
import hashlib, json, sys

out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
cases = []
for label, feed, seed in [('QuartzBath', True, 122), ('UnseededBath', True, 1), ('QuartzDry', False, 122)]:
    cells = array('H', [0]) * (512 * 512)
    def fill(x,y,w,h,m):
        for j in range(y,y+h):
            cells[j*512+x:j*512+x+w] = array('H',[m])*w
    fill(35,48,76,48,28)
    fill(38,51,70,42,161 if feed else 0)
    fill(72,72,1,1,seed)
    if sys.byteorder != 'little':
        cells.byteswap()
    raw = cells.tobytes()
    fn = label + '.u16'
    (out/fn).write_bytes(raw)
    cases.append(dict(label=label,material=122,reference_count=int(seed==122),
                      count_water=0,file=fn,sha256=hashlib.sha256(raw).hexdigest()))
(out/'suite.json').write_text(json.dumps(cases,indent=2)+'\n',encoding='utf-8')
