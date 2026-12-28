from pathlib import Path
from struct import pack
import hashlib,json
d=Path(__file__).resolve().parent
plane=bytearray(512*512*2)
def rect(x,y,w,h,m):
 assert 0<=x<x+w<=512 and 0<=y<y+h<=512
 for ay in range(y,y+h):
  at=(ay*512+x)*2;plane[at:at+w*2]=pack('<H',m)*w
for x,y,w,h in [(0,0,512,1),(0,511,512,1),(0,0,1,512),(511,0,1,512)]:rect(x,y,w,h,1)
for bay in range(4):
 x=12+122*bay
 for u,y,w,h in [(0,188,118,4),(0,306,118,4),(0,188,4,122),(114,188,4,122),(8,198,3,100),(107,198,3,100),(8,295,100,3)]:
  rect(x+u,y,w,h,28)
 for r in range(4):
  y=218+15*r
  rect(x+14,y+9,87,1,58)
  for c in range(6):
   u=x+18+13*c
   rect(u,y,11,9,69)
   rect(u+4,y+4,3,1,36)
   if bay in (0,3):rect(u+5,y+4,1,1,69)
   if bay==3:rect(u+3,y+4,1,1,8)
path=d/'SplitCastingMold.u16'
path.write_bytes(plane)
(d/'suite.json').write_text(json.dumps([dict(label='SplitCastingMold',file=path.name,material=36,reference_count=240,count_water=0,stops=[],cut=True,sha256=hashlib.sha256(plane).hexdigest())],indent=2)+'\n')
