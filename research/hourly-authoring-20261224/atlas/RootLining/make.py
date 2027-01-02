from pathlib import Path
from struct import pack
from hashlib import sha256
import json
d=Path(__file__).resolve().parent
p=bytearray(512*512*2)
def rect(x,y,w,h,m):
 for j in range(y,y+h):
  at=(j*512+x)*2;p[at:at+w*2]=pack('<H',m)*w
for x,y,w,h in [(0,0,512,1),(0,511,512,1),(0,0,1,512),(511,0,1,512)]:rect(x,y,w,h,1)
for i in range(4):
 x=12+122*i
 for a,y,w,h in [(6,187,106,3),(6,187,3,122),(109,187,3,122),(6,306,106,3)]:rect(x+a,y,w,h,1)
 rect(x+9,288,100,18,56)
 rect(x+36,284,46,4,56)
 if i<4:rect(x+57,282,2,2,195)
path=d/'RootLining.u16';path.write_bytes(p)
(d/'suite.json').write_text(json.dumps([dict(label='RootLining',file=path.name,material=195,reference_count=16,count_water=0,stops=[],cut=False,sha256=sha256(p).hexdigest())],indent=2)+'\n')

