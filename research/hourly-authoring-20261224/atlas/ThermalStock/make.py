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
for i,m in enumerate([116,116,125,125]):
 x=12+122*i
 for a,y,w,h in [(6,187,106,3),(6,187,3,122),(109,187,3,122),(6,306,106,3),(24,287,4,19),(89,287,4,19)]:rect(x+a,y,w,h,28)
 rect(x+35,285,44,7,m)
 rect(x+35,292,44,10,16)
 if i%2==0:rect(x+35,277,44,8,6)
path=d/'ThermalStock.u16';path.write_bytes(p)
(d/'suite.json').write_text(json.dumps([dict(label='ThermalStock',file=path.name,material=116,reference_count=1232,count_water=0,stops=[],cut=False,sha256=sha256(p).hexdigest())],indent=2)+'\n')
