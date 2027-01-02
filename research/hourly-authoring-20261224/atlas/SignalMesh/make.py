"""Build four paired signal paths for CyberSand, without external assets."""
from array import array
from pathlib import Path
import hashlib,json,sys
p=Path(sys.argv[1]);p.mkdir(parents=True,exist_ok=True)
rows=[]
for label,source,gap,inhibitor in [
    ('SignalIntact',True,False,False),('SignalNoSource',False,False,False),
    ('SignalBroken',True,True,False),('SignalInhibited',True,False,True)]:
    a=array('H',[0])*262144
    def rect(x,y,w,h,v):
        for j in range(y,y+h):a[j*512+x:j*512+x+w]=array('H',[v])*w
    rect(24,80,112,4,1)
    rect(24,48,2,32,1);rect(134,48,2,32,1)
    # The unpowered arm replaces just the source cell with inert wall.
    rect(34,62,1,1,147 if source else 1)
    rect(35,62,54,1,146)
    if gap:rect(61,62,3,1,0)
    if inhibitor:rect(62,61,1,1,148)
    rect(89,62,35,1,165)
    raw=a.tobytes()
    rows.append(dict(label=label,material=165,count_water=0,reference_count=35,source=source,gap=gap,inhibitor=inhibitor,file=label+'.u16',sha256=hashlib.sha256(raw).hexdigest()))
    (p/(label+'.u16')).write_bytes(raw)
(p/'suite.json').write_text(json.dumps(rows,indent=2)+'\n')

