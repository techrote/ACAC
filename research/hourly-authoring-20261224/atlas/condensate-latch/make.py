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
for j,cap in enumerate((96,96,48,96)):
 x=12+j*122
 for xx,y,w,h in [(0,185,118,3),(0,326,118,4),(0,185,3,145),(115,185,3,145),(16,203,3,55),(95,203,3,55),(16,203,82,4),
                  (13,297,92,4),(13,277,4,24),(101,277,4,24),
                  (21,277,78,4),(21,259,3,22),(96,259,3,22)]:
  rect(x+xx,y,w,h,28)
 rect(x+19,227,76,21,22)
 rect(x+19,248,76,4,cap)
 rect(x+24,270,72,7,16)
 if j!=3:rect(x+28,252,64,18,6)
path=d/'CondensateLatch.u16'
path.write_bytes(plane)
(d/'suite.json').write_text(json.dumps([dict(label='CondensateLatch',file=path.name,material=96,reference_count=912,count_water=0,stops=[],cut=True,sha256=hashlib.sha256(plane).hexdigest())],indent=2)+'\n')
