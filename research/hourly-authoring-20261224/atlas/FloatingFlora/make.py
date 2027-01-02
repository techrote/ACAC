"""Matched CyberSand floating flora pockets; no real biological inference."""
from array import array
from pathlib import Path
import hashlib,json,sys
out=Path(sys.argv[1])
cases=[]
for species,mid,wet in [('Fern',179,False),('Fern',179,True),('Lily',192,False),('Lily',192,True),('NoPlant',192,True)]:
    a=array('H',[0])*(512*512)
    def rect(x,y,w,h,m):
        for j in range(y,y+h):
            a[j*512+x:j*512+x+w]=array('H',[m])*w
    rect(30,83,158,8,1)
    rect(30,72,3,11,1)
    rect(185,72,3,11,1)
    if wet: rect(33,78,152,5,3)
    for x in (70,110,150):
        if species!='NoPlant': rect(x,77,1,1,mid)
        rect(x-1,77,1,1,139)
    if sys.byteorder!='little': a.byteswap()
    raw=a.tobytes()
    label=species+('Wet' if wet else 'Dry')
    filename=label+'.u16'
    (out/filename).write_bytes(raw)
    cases.append(dict(label=label,file=filename,sha256=hashlib.sha256(raw).hexdigest(),
        material=mid,reference_count=0 if species=='NoPlant' else 3,count_water=760 if wet else 0))
(out/'suite.json').write_text(json.dumps(cases,indent=2)+'\n',encoding='utf-8')
