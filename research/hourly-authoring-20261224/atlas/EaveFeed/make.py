"""Author matched eave fire bays; generate editable Workbench material planes locally."""
from pathlib import Path
from struct import pack
import hashlib, json, sys
root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
root.mkdir(parents=True, exist_ok=True)
cases=[]
for material,label in [(46,"OakTankFeed"),(47,"ThatchTankFeed")]:
    plane=bytearray(512*512*2)
    def put(x,y,value):
        assert 0 <= x < 512 and 0 <= y < 512
        i=(y*512+x)*2
        plane[i:i+2]=pack('<H',value)
    def free(x,y):
        i=(y*512+x)*2
        return plane[i:i+2]==b'\x00\x00'
    def rect(x,y,w,h,value):
        for v in range(y,y+h):
            for u in range(x,x+w):
                put(u,v,value)
    def water(cells,dose):
        targets=[(u,v) for u,v in cells if free(u,v)][:dose]
        assert len(targets)==dose
        for u,v in targets:
            put(u,v,3)
    for a in [(0,0,512,1),(0,511,512,1),(0,0,1,512),(511,0,1,512)]:
        rect(*a,1)
    for i,dose in enumerate([0,800,2600,2600]):
        x=12+122*i
        for a in [(x,180,118,3),(x,324,118,4),(x,180,3,148),(x+115,180,3,148),
                  (x+3,308,112,8),(x+12,284,52,6),(x+16,223,99,3)]:
            rect(*a,28)
        rect(x+12,275,48,9,16)
        rect(x+12,235,84,12,material)
        rect(x+84,247,12,26,material)
        rect(x+16,247,10,13,material)
        rect(x+13,260,34,15,6)
        if i in (1,2):
            water(((u,v) for v in range(307,246,-1) for u in range(x+3,x+115)),dose)
        if i==3:
            water(((u,v) for v in range(222,183,-1) for u in range(x+4,x+114)),dose)
    path=root/(label+'.u16')
    path.write_bytes(plane)
    cases.append(dict(label=label,file=path.name,material=material,reference_count=1450*4,
                      count_water=6000,sha256=hashlib.sha256(plane).hexdigest()))
(root/'suite.json').write_text(json.dumps(cases,indent=2)+'\n',encoding='utf-8')
