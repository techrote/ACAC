from pathlib import Path
from struct import pack
import hashlib,json
d=Path(__file__).resolve().parent
plane=bytearray(512*512*2)
def rect(x,y,w,h,m):
 assert 0<=x<x+w<=512 and 0<=y<y+h<=512
 for ay in range(y,y+h):
  p=2*(ay*512+x)
  plane[p:p+2*w]=pack('<H',m)*w
for x,y,w,h in [(0,0,512,1),(0,511,512,1),(0,0,1,512),(511,0,1,512)]:rect(x,y,w,h,1)
for j in range(4):
 x=12+j*122
 for xx,y,w,h in [(0,181,118,3),(0,366,118,4),(0,181,3,189),(115,181,3,189),(8,313,101,5),(8,233,3,85),(106,243,3,75),(63,281,4,32),(8,318,3,37),(106,318,3,37),(8,352,101,4)]:
  rect(x+xx,y,w,h,28)
 if j>0:rect(x+11,281,52,32,3)
 rect(x+19,246,36,10,16)
path=d/'DrainBeforeSpill.u16'
path.write_bytes(plane)
(d/'suite.json').write_text(json.dumps([dict(label='DrainBeforeSpill',file=path.name,material=16,reference_count=1440,count_water=4992,stops=[],cut=True,sha256=hashlib.sha256(plane).hexdigest())],indent=2)+'\n')
