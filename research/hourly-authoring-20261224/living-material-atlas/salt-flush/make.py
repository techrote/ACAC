from pathlib import Path
from struct import pack
from hashlib import sha256
import json
d=Path(__file__).resolve().parent
p=bytearray(512*512*2)
def rect(x,y,w,h,m):
    for yy in range(y,y+h):
        k=2*(yy*512+x)
        p[k:k+2*w]=pack('<H',m)*w
for x,y,w,h in [(0,0,512,1),(0,511,512,1),(0,0,1,512),(511,0,1,512)]:
    rect(x,y,w,h,1)
for i,(feed,salt,sealed) in enumerate([(3,False,False),(3,True,False),(24,False,False),(3,False,True)]):
    x=12+122*i
    for a,y,w,h in [(6,187,106,3),(6,187,3,137),(109,187,3,137),(6,321,106,3)]:
        rect(x+a,y,w,h,28)
    # Narrow straight drop, drawn from the matching feed head.
    rect(x+36,198,4,90,28)
    rect(x+76,198,4,90,28)
    rect(x+40,203,36,18,feed)
    if salt: rect(x+40,221,36,16,23)
    # A gate spanning the wetted channel only in the matched closed control.
    if sealed: rect(x+40,249,36,4,28)
    rect(x+31,312,54,4,28)
    rect(x+31,284,4,28,28)
    rect(x+81,284,4,28,28)
    rect(x+42,301,31,11,32)
file=d/'SaltFlush.u16'
file.write_bytes(p)
(d/'suite.json').write_text(json.dumps([dict(label='SaltFlush',file=file.name,material=32,reference_count=1364,count_water=1944,stops=[],cut=False,sha256=sha256(p).hexdigest())],indent=2)+'\n')

