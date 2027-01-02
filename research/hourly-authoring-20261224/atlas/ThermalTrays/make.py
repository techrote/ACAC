"""CyberSand Atlas: identical game-only trays with a cold control for each specimen."""
from array import array
from pathlib import Path
import hashlib,json,sys

out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
cases=[]
for material,mid in [('Wax',125),('Shield',131),('Ice',9)]:
    for hot in (False,True):
        label=material+('Lava' if hot else 'Cold')
        cells=array('H',[0])*(512*512)
        def fill(x,y,w,h,m):
            for j in range(y,y+h):cells[j*512+x:j*512+x+w]=array('H',[m])*w
        fill(56,49,3,44,28)
        fill(85,49,3,44,28)
        fill(56,91,32,3,28)
        fill(59,61,26,12,mid)
        if hot:fill(59,54,26,7,8)
        if sys.byteorder!='little':cells.byteswap()
        raw=cells.tobytes();fn=label+'.u16';(out/fn).write_bytes(raw)
        cases.append(dict(label=label,material=mid,reference_count=312,count_water=0,
                          file=fn,sha256=hashlib.sha256(raw).hexdigest()))
(out/'suite.json').write_text(json.dumps(cases,indent=2)+'\n',encoding='utf-8')
