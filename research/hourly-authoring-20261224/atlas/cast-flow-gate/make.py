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
 for a,y,w,h in [(7,187,104,3),(7,187,3,126),(108,187,3,126),(7,310,104,3),
 (23,199,3,22),(92,199,3,22),(10,250,16,3),(92,250,16,3),
 (26,250,13,3),(79,250,13,3)]:
  rect(x+a,y,w,h,28)
 rect(x+26,219,66,2,53)
 rect(x+26,203,66,16,3)
 for k in range(20):
  q=x+39+2*k
  rect(q,250,1,3,69)
  rect(q+1,252,1,1,53)
  if b==2: rect(q+1,251,1,1,35)
  elif b!=1 or k%2==0: rect(q+1,251,1,1,36)
 rect(x+79,250,1,3,69)
path=d/'CastFlowGate.u16';path.write_bytes(p)
(d/'suite.json').write_text(json.dumps([dict(label='CastFlowGate',file=path.name,material=36,reference_count=50,count_water=4224,stops=[],cut=True,sha256=hashlib.sha256(p).hexdigest())],indent=2)+'\n')
