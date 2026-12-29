from pathlib import Path
from struct import pack
from hashlib import sha256
import json
d=Path(__file__).resolve().parent
p=bytearray(512*512*3)
def rect(x,y,w,h,m):
    for yy in range(y,y+h):
        at=3*(yy*512+x)
        p[at:at+3*w]=pack('<HB',m,0)*w
for x,y,w,h in [(0,0,512,1),(0,511,512,1),(0,0,1,512),(511,0,1,512)]:
    rect(x,y,w,h,1)
for i in range(4):
    x=12+122*i
    def r(a,y,w,h,m=28): rect(x+a,y,w,h,m)
    for a,y,w,h in [(3,157,113,3),(3,157,3,151),(113,157,3,151),(3,305,113,3)]: r(a,y,w,h)
    r(10,167,19,19); r(12,169,15,15,3 if i==1 else 24)
    r(26,178,1,1,287)
    r(27,178,26,1,294)
    if i==2: r(38,178,1,1,0)
    r(53,178,1,1,300)
    r(51,179,2,65); r(54,179,2,65)
    if i==3: r(53,213,1,2)
    r(53,244,1,1,290)
    r(54,244,44,1,294)
    r(78,245,20,1,300)
    r(77,246,1,58); r(98,246,1,58)
    # Tangible receiver inventory; actual glass physically drops, not scripted.
    r(77,226,1,18); r(98,226,1,18)
    # Keep the bus above the independently falling output.
    r(54,245,23,1)
file=d/'CulletInterlock.play'
file.write_bytes(p)
(d/'suite.json').write_text(json.dumps([dict(label='CulletInterlock',file=file.name,material=300,stops=[],sha256=sha256(p).hexdigest())],indent=2)+'\n')
