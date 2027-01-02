from pathlib import Path
from struct import pack
import hashlib,json
d=Path(__file__).resolve().parent
plane=bytearray(512*512*2)
def rect(x,y,w,h,m):
 assert 0<=x<x+w<=512 and 0<=y<y+h<=512
 for ay in range(y,y+h):
  p=2*(ay*512+x); plane[p:p+2*w]=pack('<H',m)*w
for x,y,w,h in [(0,0,512,1),(0,511,512,1),(0,0,1,512),(511,0,1,512)]:rect(x,y,w,h,1)
for bay in range(4):
 x=12+122*bay
 for u,y,w,h in [(0,188,118,4),(0,306,118,4),(0,188,4,122),(114,188,4,122),(8,198,3,101),(107,198,3,101),(8,296,100,3)]:
  rect(x+u,y,w,h,28)
 for row in range(6):
  y=212+11*row
  rect(x+15,y-2,86,1,58)
  for col in range(8):
   u=x+16+11*col
   rect(u,y,7,5,62)
   rect(u+2,y+2,1,1,148 if bay>=2 else 62)
   rect(u+3,y+2,1,1,142)
   rect(u+4,y+2,1,1,62 if bay==1 else 139)
path=d/'MorphSocket.u16'
path.write_bytes(plane)
(d/'suite.json').write_text(json.dumps([dict(label='MorphSocket',file=path.name,material=142,reference_count=192,count_water=0,stops=[],cut=True,sha256=hashlib.sha256(plane).hexdigest())],indent=2)+'\n')
