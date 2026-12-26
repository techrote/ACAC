"""Five fresh 512-square in-game feed-contact pockets."""
from array import array
from pathlib import Path
import hashlib,json,sys
out=Path(sys.argv[1])
cases=[]
for label,mid,feed in [('SeedContact',141,'touch'),('SeedIsolated',141,'isolated'),
 ('SeedNoFeed',141,'none'),('BranchContact',143,'touch'),('BranchNoFeed',143,'none'),
 ('FeedOnly',141,'blank')]:
    a=array('H',[0])*(512*512)
    def rect(x,y,w,h,m):
        for j in range(y,y+h):
            a[j*512+x:j*512+x+w]=array('H',[m])*w
    rect(33,82,148,6,1)
    rect(33,66,4,16,1)
    rect(177,66,4,16,1)
    for x in (65,110,155):
        if feed!='blank': rect(x,79,3,3,mid)
        if feed in ('touch','blank'): rect(x-15,77,15,5,139)
        if feed=='isolated':
            rect(x-16,77,15,5,139)
            rect(x-1,75,1,7,1)
    if sys.byteorder!='little': a.byteswap()
    raw=a.tobytes()
    sha=hashlib.sha256(raw).hexdigest()
    file=label+'.u16'
    (out/file).write_bytes(raw)
    cases.append(dict(label=label,file=file,sha256=sha,material=mid,feed=feed,
        reference_count=0 if feed=='blank' else 27,count_water=0))
(out/'suite.json').write_text(json.dumps(cases,indent=2)+'\n',encoding='utf-8')
