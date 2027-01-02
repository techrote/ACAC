"""Editable reservoir gate controls for two native fuels. These are game-cell experiments."""
from pathlib import Path
from struct import pack
import hashlib,json
d=Path(__file__).resolve().parent
cases=[]
for label,stock in [('CorkDropQuench',91),('PaperDropQuench',94)]:
 plane=bytearray(512*512*2)
 def rect(x,y,w,h,m):
  assert 0<=x<x+w<=512 and 0<=y<y+h<=512
  for ay in range(y,y+h):
   p=2*(ay*512+x)
   plane[p:p+2*w]=pack('<H',m)*w
 for x,y,w,h in [(0,0,512,1),(0,511,512,1),(0,0,1,512),(511,0,1,512)]:rect(x,y,w,h,1)
 for j in range(4):
  x=12+j*122
  for xx,y,w,h in [(0,181,118,3),(0,324,118,4),(0,181,3,147),(115,181,3,147),(16,242,82,4),(16,212,3,34),(95,212,3,34),(18,311,82,5),(18,292,4,22),(96,292,4,22)]:
   rect(x+xx,y,w,h,28)
  if j!=2:rect(x+19,220,76,22,3)
  rect(x+23,302,72,9,16)
  if j!=3:rect(x+39,293,35,9,6)
  for xx in (23,77):rect(x+xx,282,18,5,stock)
 f=d/(label+'.u16');f.write_bytes(plane)
 cases.append(dict(label=label,file=f.name,material=stock,reference_count=4*2*18*5,count_water=3*76*22,stops=[28,28],cut=True,sha256=hashlib.sha256(plane).hexdigest()))
(d/'suite.json').write_text(json.dumps(cases,indent=2)+'\n')
