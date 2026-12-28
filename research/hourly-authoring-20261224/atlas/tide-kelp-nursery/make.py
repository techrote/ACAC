from pathlib import Path
from struct import pack
import hashlib,json
d=Path(__file__).resolve().parent
p=bytearray(512*512*2)
def rect(x,y,w,h,m):
 assert 0<=x<x+w<=512 and 0<=y<y+h<=512
 for j in range(y,y+h):
  at=(j*512+x)*2;p[at:at+w*2]=pack('<H',m)*w
for x,y,w,h in [(0,0,512,1),(0,511,512,1),(0,0,1,512),(511,0,1,512)]:rect(x,y,w,h,1)
for b in range(4):
 x=12+122*b
 for a,y,w,h in [(6,187,106,3),(6,187,3,122),(109,187,3,122),(6,306,106,3),(17,195,3,98),(98,195,3,98),(17,292,84,3),(20,217,78,3)]:
  rect(x+a,y,w,h,28)
 rect(x+20,196,78,21,24 if b==1 else 3)
 for q,seed_y in ((35,268),(59,270),(83,272)):
  rect(x+q-2,217,5,3,0 if b<2 else 53)
  rect(x+q,seed_y,1,1,151)
  rect(x+q,seed_y+1,1,291-seed_y,28)
  rect(x+q-2,295,5,2,35)
path=d/'TideKelpNursery.u16';path.write_bytes(p)
(d/'suite.json').write_text(json.dumps([dict(label='TideKelpNursery',file=path.name,material=151,reference_count=12,count_water=4914,stops=[],cut=True,sha256=hashlib.sha256(p).hexdigest())],indent=2)+'\n')
