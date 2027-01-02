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
    for a,y,w,h in [(4,156,148,3),(4,156,3,159),(149,156,3,159),(4,312,148,3)]: r(a,y,w,h)
    # Upper exhaust plenum, middle separator, and lower granular catch; no bypasses.
    for y in (205,264):
        r(7,y,142,2)
    r(45,205,65,2,[209,28,0][i])
    r(35,264,85,2,[208,28,0][i])
    # Identical finite loads in each bay. Sand starts just over the screen.
    r(66,246,23,9,2)
    r(36,252,20,7,3)
    r(57,212,38,5,4)
    # Visual bracing outside the fluid aperture.
    r(9,164,2,33,58);r(145,164,2,33,58)
file=d/'Counterflow.play'
file.write_bytes(p)
(d/'suite.json').write_text(json.dumps([dict(label='Counterflow',file=file.name,material=208,stops=[],sha256=sha256(p).hexdigest())],indent=2)+'\n')
