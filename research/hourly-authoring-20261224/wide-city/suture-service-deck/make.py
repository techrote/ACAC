
from pathlib import Path
import hashlib,json,struct,sys
p=Path(sys.argv[1])
raw=(p/'wide-play.u16').read_bytes()
digest=hashlib.sha256(raw).hexdigest()
assert digest=='9b2af2e11b021693c0608d18983bdecf73eeaf389b830bb108cb6dab8ee2727a'
a=memoryview(raw).cast('H')
assert a[303*8192+5255]==62 and a[299*8192+5308]==62 and a[319*8192+5401]==50
rects=[]
# Keep the western ascent. Replace its crest and the 21-cell drop with a tram-service landing and grade.
# Open the underside of the hanging girder; retain its roof connection and the existing hall floor.
rects.append([5285,259,13,9,0])
rects.append([5256,295,58,10,0])
for x in range(5256,5485):
    y=303-((x-5256)*5)//43 if x<5299 else 298 if x<5320 else min(318,298+((x-5320)*21)//79)
    rects.append([x,y,1,min(321-y,4),62])
# Actual footings under the new span, not decorative obstructions in the passage.
rects.extend([[5314,302,5,17,58],[5351,310,4,9,58],[5374,316,4,3,58]])
# The disabled standby craft is off the service throat, on the existing eastern apron.
b=bytearray(raw)
for x,y,w,h,m in rects:
    assert 5256<=x<x+w<=5485 and 259<=y<y+h<=330
    for row in range(y,y+h):
        n=(row*8192+x)*2
        b[n:n+w*2]=struct.pack('<H',m)*w
delta=sum(a[i]!=cell for i,cell in enumerate(memoryview(b).cast('H')))
print('EDIT',delta,hashlib.sha256(b).hexdigest())
Path('deck.json').write_text(json.dumps(dict(schema=1,extent=[8192,512],baseline_sha256=digest,variant_sha256=hashlib.sha256(b).hexdigest(),edited_cells=delta,rects=rects,staging={"acrobat_spawn":[5460,307],"drifter_bay":[5590,300]}),indent=2)+'\n',encoding='utf-8',newline='\n')


