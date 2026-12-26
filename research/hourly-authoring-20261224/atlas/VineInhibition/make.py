
"""Four fictional CyberSand vine/inhibitor contacts with identical vine starts."""
from array import array
from pathlib import Path
import hashlib,json,sys
out=Path(sys.argv[1])
cases=[]
for name,marker,distance in [('Open',0,0),('WallContact',1,1),('InhibitorContact',148,1),('InhibitorOffset',148,2)]:
    plane=array('H',[0])*(512*512)
    for y in range(83,89):
        for x in range(40,200): plane[y*512+x]=1
    for x in (63,99,135,171):
        plane[82*512+x]=150
        if marker: plane[82*512+x+distance]=marker
    if sys.byteorder!='little': plane.byteswap()
    b=plane.tobytes()
    fn=name+'.u16'
    (out/fn).write_bytes(b)
    cases.append(dict(label=name,material=150,reference_count=4,count_water=0,file=fn,sha256=hashlib.sha256(b).hexdigest()))
(out/'suite.json').write_text(json.dumps(cases,indent=2)+'\n',encoding='utf-8')
