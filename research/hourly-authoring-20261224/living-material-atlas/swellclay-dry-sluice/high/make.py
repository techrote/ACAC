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
for x,y,w,h in [(0,0,512,1),(0,511,512,1),(0,0,1,512),(511,0,1,512)]: rect(x,y,w,h,1)
for i in range(3):
    x=15+162*i
    def r(a,y,w,h,m=28): rect(x+a,y,w,h,m)
    # Housing, two visible reservoirs separated by a one-cell passage.
    for a,y,w,h in [(4,222,148,3),(4,222,3,65),(149,222,3,65),(4,284,148,3),(7,257,19,3),(26,234,3,22),(26,257,3,24),(126,234,3,22),(126,257,3,24),(29,253,97,3),(29,257,97,3)]:
        r(a,y,w,h)
    # Reservoir pipe: one cell high at y256, x=26..128. 25 powder cells fit into a floor-pocket one cell deep.
    r(49,257,25,1,233)
    # Separate shallow dry rubble catch; adjacent water drains on the right.
    r(48,260,1,2); r(49,261,25,1); r(73,260,1,24)
    # Side-feed well, wall above prevents direct bypass; one horizontal contact at the bed edge.
    r(74,258,1,1,0)
    r(75,258,8,1,3 if i!=2 else 0)
    # Gate between the finite oil stock and passage.
    r(26,256,3,1,28)
    r(9,243,14,10,16)
    # Make the receiving chamber a visible lined sump with separate lower catch.
    r(131,270,15,3,58);r(145,260,2,10,58)
    # Rear-only visual layers are deliberately omitted: exact materials and dry negatives are readable.
file=d/'SwellClayDrySluiceHigh.play'
file.write_bytes(p)
(d/'suite.json').write_text(json.dumps([dict(label='SwellClayDrySluiceHigh',file=file.name,material=233,stops=[],sha256=sha256(p).hexdigest())],indent=2)+'\n')

