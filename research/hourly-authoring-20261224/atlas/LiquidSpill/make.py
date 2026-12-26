"""CyberSand pocket: matched open-spill geometry for Mercury, Water and a fixed negative."""
from pathlib import Path
from array import array
import hashlib,json,sys
out=Path(sys.argv[1])
rows=[]
for label,mat in [('MercurySpill',33),('WaterSpill',3),('WallControl',1)]:
    a=array('H',[0])*(512*512)
    def rect(x,y,w,h,m):
        for j in range(y,y+h):
            a[j*512+x:j*512+x+w]=array('H',[m])*w
    rect(32,35,4,66,28); rect(194,35,4,66,28); rect(32,97,166,4,28)
    rect(36,61,54,4,28)
    rect(43,51,46,10,mat)
    if sys.byteorder!='little': a.byteswap()
    raw=a.tobytes()
    file=label+'.u16'
    (out/file).write_bytes(raw)
    rows.append(dict(label=label,file=file,material=mat,reference_count=460,
        count_water=460 if mat==3 else 0,sha256=hashlib.sha256(raw).hexdigest()))
(out/'suite.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8')
