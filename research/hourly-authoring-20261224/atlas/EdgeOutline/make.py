
"""Four identical-coordinate CyberSand pockets for a tip/substrate comparison."""
from array import array
from pathlib import Path
import hashlib,json,sys
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
cases=[]
for label,base,tip in [('WallTip',1,True),('GlassTip',35,True),('FreeTip',0,True),('WallNoTip',1,False)]:
    cells=array('H',[0])*(512*512)
    if base:
        for y in range(64,76):
            cells[y*512+64:y*512+88]=array('H',[base])*24
    if tip: cells[63*512+64]=164
    if sys.byteorder!='little':cells.byteswap()
    raw=cells.tobytes();fn=label+'.u16';(out/fn).write_bytes(raw)
    cases.append(dict(label=label,substrate=base,material=164,reference_count=int(tip),count_water=0,
                      file=fn,sha256=hashlib.sha256(raw).hexdigest()))
(out/'suite.json').write_text(json.dumps(cases,indent=2)+'\n',encoding='utf-8')
