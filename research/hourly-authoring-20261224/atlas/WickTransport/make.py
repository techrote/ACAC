"""Matched 512-square Wick Fibre transport controls. This is a game fixture."""
from array import array
from pathlib import Path
import hashlib,json,sys

out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
cases=[]
for label,liquid,gap in [('IntactOil',16,False),('GapOil',16,True),('NoFeed',0,False),('IntactWater',3,False)]:
    cells=array('H',[0])*(512*512)
    def fill(x,y,w,h,m):
        for j in range(y,y+h):cells[j*512+x:j*512+x+w]=array('H',[m])*w
    fill(37,46,3,48,28)
    fill(108,46,3,48,28)
    fill(37,91,74,3,28)
    if liquid:fill(40,83,68,8,liquid)
    fill(70,68,4,15,162)
    if gap:fill(70,76,4,3,0)
    if sys.byteorder!='little':cells.byteswap()
    raw=cells.tobytes();fn=label+'.u16';(out/fn).write_bytes(raw)
    cases.append(dict(label=label,material=162,reference_count=48 if gap else 60,count_water=544 if liquid==3 else 0,
        count_oil=544 if liquid==16 else 0,file=fn,sha256=hashlib.sha256(raw).hexdigest()))
(out/'suite.json').write_text(json.dumps(cases,indent=2)+'\n',encoding='utf-8')
