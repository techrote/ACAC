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
for i,(water,open_chimney,lit) in enumerate([(False,True,True),(True,True,True),(True,False,True),(True,True,False)]):
    x=12+122*i
    for a,y,w,h in [(6,187,106,3),(6,187,3,137),(109,187,3,137),(6,321,106,3)]:
        rect(x+a,y,w,h,28)
    rect(x+9,250,100,4,28)
    if open_chimney: rect(x+33,250,27,4,0)
    # Constant receiver geometry, mechanically separated from the firebox.
    rect(x+65,231,42,3,28)
    rect(x+65,216,3,15,28)
    rect(x+104,216,3,15,28)
    if water: rect(x+68,221,36,10,3)
    # Inert trough plus oil, with a fixed starter across the oil surface.
    rect(x+20,310,76,4,28)
    rect(x+20,289,4,21,28)
    rect(x+92,289,4,21,28)
    rect(x+24,300,68,10,16)
    if lit: rect(x+30,294,56,6,6)
file=d/'SmokeReceiver.u16'
file.write_bytes(p)
(d/'suite.json').write_text(json.dumps([dict(label='SmokeReceiver',file=file.name,material=16,reference_count=2720,count_water=1080,stops=[],cut=False,sha256=sha256(p).hexdigest())],indent=2)+'\n')
