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
    r(48,258,1,7); r(49,264,25,1,146); r(73,260,1,24)
    # Alternating falling DropGlass support and stationary wire ribs. Every gate has a neighbouring active wire.
    for a in range(49,73):
        if (a-49)%2==0:
            r(a,258,1,1,300)
            r(a,259,1,5,0)
        else:
            r(a,258,1,6,146)
    # For intact and dry arms, the separate delayed catch bus runs around the floor.
    r(73,260,1,5,146); r(73,264,1,21,146)
    r(74,284,52,1,146);r(125,260,1,24,146)
    # Side-feed well, wall above prevents direct bypass; one horizontal contact at the bed edge.
    # Single supported Water cell at the actual drain; unlike a shallow horizontal
    # well there is no supported residual Water behind the floor electronics.
    r(74,258,1,1,3)
    r(74,259,1,1,300)
    # Sensor two rows from the drain, U-shaped delay path returns to the gate.
    r(75,257,1,1,251);r(76,257,7,1,222);r(82,258,1,1,222);r(75,259,8,1,222)
    # Separate longer branch from the top of the U, around the outer floor.
    r(83,257,16,1,222);r(99,257,27,1,146);r(125,258,1,2,146)
    if i==1:
        r(78,259,2,1,28);r(91,257,2,1,28)
    # Gate between the finite oil stock and passage.
    r(26,256,3,1,0)
    r(9,233,14,20,16)
    # Make the receiving chamber a visible lined sump with separate lower catch.
    r(131,270,15,3,58);r(145,260,2,10,58)
    # Independent receiver-side OilFloat circuit. A full floor sensor strip
    # samples actual delivered Oil; its lower wire is isolated from the upstream bus.
    r(129,284,20,1,286); r(129,285,21,1,146); r(149,225,1,60,146)
    # Break only the output wire in bay 3, leaving its actual upstream sluice intact.
    if i==2: r(149,264,1,2,28)
    # Isolated salt/Water cartridge above Oil receiver, no contact between liquids.
    r(130,225,18,1); r(130,225,1,29); r(147,225,1,29); r(130,253,18,1)
    r(136,226,1,11); r(138,226,1,11); r(137,226,1,9,23)
    r(137,236,1,1,253); r(138,236,12,1,146)
    # Raise water basin onto an actual selective Brine-corrodible BareMesh floor.
    r(132,241,14,4,3)
    r(131,246,16,1,316)
    # Three exposed SaltBladders above their real SpentLoam substrate in the receiving pit.
    for a in (132,136,140):
        r(a,249,1,1,284);r(a,250,1,1,215)
    # A local sealed control inside the same collecting chamber.
    r(144,248,3,1,28);r(144,248,1,5,28);r(146,248,1,5,28);r(144,252,3,1,28)
    r(145,249,1,1,284);r(145,250,1,1,215)
    # Rear-only visual layers are deliberately omitted: exact materials and dry negatives are readable.
file=d/'BrineCorrosionCatchRefined.play'
file.write_bytes(p)
(d/'suite.json').write_text(json.dumps([dict(label='BrineCorrosionCatchRefined',file=file.name,material=233,stops=[],sha256=sha256(p).hexdigest())],indent=2)+'\n')

