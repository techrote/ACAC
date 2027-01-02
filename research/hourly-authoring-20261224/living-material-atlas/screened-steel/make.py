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
for i in range(3):
    x=15+162*i
    def r(a,y,w,h,m=28): rect(x+a,y,w,h,m)
    for a,y,w,h in [(4,156,148,3),(4,156,3,159),(149,156,3,159),(4,312,148,3),
        (38,177,3,120),(109,177,3,120),(38,294,74,3),(7,180,31,2),(112,180,37,2),
        (9,194,2,101),(145,194,2,101)]: r(a,y,w,h)
    # Sieve feeds stock down the same shaft onto the top face of the billet.
    r(41,224,68,2,208)
    if i != 1: r(44,208,62,12,27)
    # One-cell billet exposes the bottom to the lava jacket without losing coal into it.
    r(41,289,68,1,268)
    r(41,293,68,1,28); r(41,290,68,3,8 if i != 2 else 28)
    for y in (237,260,282):
        r(15,y,17,2,58); r(119,y,20,2,58)
file=d/'ScreenedSteel.play'
file.write_bytes(p)
(d/'suite.json').write_text(json.dumps([dict(label='ScreenedSteel',file=file.name,material=268,stops=[],sha256=sha256(p).hexdigest())],indent=2)+'\n')


