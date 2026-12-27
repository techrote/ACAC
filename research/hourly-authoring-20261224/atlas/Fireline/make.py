from pathlib import Path
from struct import pack
import hashlib,json,sys
root=Path(sys.argv[1])
plane=bytearray(512*512*2)
def rect(x,y,w,h,m):
    for r in range(y,y+h):
        i=(r*512+x)*2
        plane[i:i+2*w]=pack('<H',m)*w
for v in [(0,0,512,1),(0,511,512,1),(0,0,1,512),(511,0,1,512)]:
    rect(*v,1)
for i in range(4):
    x=12+122*i
    # Four identical inspection bays and catch trays, with no printed labels.
    rect(x,180,3,148,28); rect(x+115,180,3,148,28)
    rect(x,180,118,3,28); rect(x,324,118,4,28)
    rect(x+3,315,112,9,28)
    # A fire pocket, connected oil carrier and wicker shelf and raised witness stock.
    rect(x+14,291,87,4,28)
    rect(x+14,282,87,9,16)
    rect(x+32,273,42,9,92)
    rect(x+74,258,27,30,7)
    if i!=3: rect(x+14,274,18,8,6)
    if i==1:
        # Full-height firebreak replaces the middle of the same carrier path.
        rect(x+50,183,8,132,28)
    if i==2:
        # Cap-sized charge falls through the open shaft onto the carrier.
        rect(x+25,245,44,14,3)
(root/'OilRacewayGrid.u16').write_bytes(plane)
spec=dict(label='OilRacewayGrid',file='OilRacewayGrid.u16',material=92,reference_count=(42*9*4-8*9),
          count_water=44*14,sha256=hashlib.sha256(plane).hexdigest())
(root/'suite.json').write_text(json.dumps([spec],indent=2)+'\n',encoding='utf-8')
