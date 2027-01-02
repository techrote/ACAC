"""Six in-game sodium/salt/wall contact comparisons with identical trays."""
from array import array
from pathlib import Path
import hashlib,json,sys
out=Path(sys.argv[1])
rows=[]
for name,material in [('Sodium',25),('Salt',23),('Wall',1)]:
 for wet in (False,True):
    a=array('H',[0])*(512*512)
    def rect(x,y,w,h,m):
        for j in range(y,y+h):
            a[j*512+x:j*512+x+w]=array('H',[m])*w
    rect(38,40,4,55,28);rect(154,40,4,55,28);rect(38,95,120,4,28)
    if wet: rect(42,72,112,23,3)
    rect(94,66,8,8,material)
    if sys.byteorder!='little': a.byteswap()
    raw=a.tobytes()
    label=name+('Wet' if wet else 'Dry')
    file=label+'.u16'
    (out/file).write_bytes(raw)
    rows.append(dict(label=label,file=file,material=material,wet=wet,reference_count=64,
        count_water=(112*23-8*2 if wet else 0),sha256=hashlib.sha256(raw).hexdigest()))
(out/'suite.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8')
