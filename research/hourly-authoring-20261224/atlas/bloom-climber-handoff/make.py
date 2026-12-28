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
 for a,y,w,h in [(6,187,106,3),(6,187,3,122),(109,187,3,122),(6,306,106,3),(18,294,80,3),(18,200,80,2)]:
  rect(x+a,y,w,h,28)
 for q in (34,59,84):
  rect(x+q,282,1,1,153)
  if b==0: rect(x+q-1,210,1,73,62)
  if b==1: rect(x+q,283,1,1,62)
path=d/'BloomClimberHandoff.u16';path.write_bytes(p)
(d/'suite.json').write_text(json.dumps([dict(label='BloomClimberHandoff',file=path.name,material=153,reference_count=12,count_water=0,stops=[],cut=True,sha256=hashlib.sha256(p).hexdigest())],indent=2)+'\n')
