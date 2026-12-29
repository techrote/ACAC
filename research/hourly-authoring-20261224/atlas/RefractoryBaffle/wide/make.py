from pathlib import Path
from struct import pack
from hashlib import sha256
import json

d = Path(__file__).resolve().parent
p = bytearray(512 * 512 * 2)
def rect(x,y,w,h,m):
    for j in range(y,y+h):
        at = (j*512+x)*2
        p[at:at+w*2] = pack('<H',m)*w
for x,y,w,h in [(0,0,512,1),(0,511,512,1),(0,0,1,512),(511,0,1,512)]:
    rect(x,y,w,h,1)
for i,(stock,slot,lit) in enumerate([(116,True,True),(116,False,True),(28,True,True),(116,True,False)]):
    x = 12 + 122*i
    for a,y,w,h in [(6,187,106,3),(6,187,3,137),(109,187,3,137),(6,321,106,3)]:
        rect(x+a,y,w,h,28)
    rect(x+9,291,100,4,28)
    if slot:
        rect(x+34,291,46,4,0)
    rect(x+35,283,44,8,stock)
    rect(x+23,311,72,10,16)
    if i == 3: rect(x+39,307,36,4,8)
    if lit:
        rect(x+35,275,44,8,6)

path = d/'BaffleWideDrop.u16'
path.write_bytes(p)
(d/'suite.json').write_text(json.dumps([dict(label='BaffleWideDrop',file=path.name,material=116,reference_count=1056,count_water=0,stops=[],cut=False,sha256=sha256(p).hexdigest())],indent=2)+'\n')

