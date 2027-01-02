"""Matched water troughs over earth construction materials, with open/closed controls."""
from array import array
from pathlib import Path
import hashlib,json,sys
out=Path(sys.argv[1])
cases=[]
for label,mid,slit in [('PackedEarth',56,False),('RammedEarth',109,False),('AdobeBrick',102,False),('ClosedWall',1,False),('OpenSlit',1,True)]:
    a=array('H',[0])*(512*512)
    def rect(x,y,w,h,m):
        for j in range(y,y+h):
            a[j*512+x:j*512+x+w]=array('H',[m])*w
    rect(34,28,6,67,1)
    rect(160,28,6,67,1)
    rect(34,88,132,7,1)
    rect(40,48,120,7,mid)
    if slit: rect(94,48,12,7,0)
    rect(46,39,108,9,3)
    if sys.byteorder!='little': a.byteswap()
    raw=a.tobytes()
    sha=hashlib.sha256(raw).hexdigest()
    filename=label+'.u16'
    (out/filename).write_bytes(raw)
    cases.append(dict(label=label,file=filename,sha256=sha,material=mid,
        reference_count=sum(n==mid for n in memoryview(raw).cast("H")),count_water=972))
(out/'suite.json').write_text(json.dumps(cases,indent=2)+'\n',encoding='utf-8')
