"""Build the editable four-bay Eave Shutter lesson."""
from pathlib import Path
from struct import pack
import hashlib,json,sys
root=Path(sys.argv[1] if len(sys.argv)>1 else '.')
cases=[]
for material,label in [(46,'OakShutter'),(47,'ThatchShutter')]:
 plane=bytearray(512*512*2)
 def put(x,y,m):
  i=(y*512+x)*2
  plane[i:i+2]=pack('<H',m)
 def rect(x,y,w,h,m):
  assert 0<=x<x+w<=512 and 0<=y<y+h<=512
  for v in range(y,y+h):
   for u in range(x,x+w): put(u,v,m)
 def water(x,dose,start,end):
  targets=[(u,v) for v in range(start,end,-1) for u in range(x+3,x+115) if plane[(v*512+u)*2:(v*512+u)*2+2]==b'\0\0'][:dose]
  assert len(targets)==dose
  for u,v in targets:put(u,v,3)
 for a in [(0,0,512,1),(0,511,512,1),(0,0,1,512),(511,0,1,512)]:rect(*a,1)
 for n in range(4):
  x=12+122*n
  for a in [(x,180,118,3),(x,324,118,4),(x,180,3,148),(x+115,180,3,148),(x+3,308,112,8),(x+7,284,52,6),(x+3,223,112,3)]:
   rect(*a,28)
  rect(x+7,275,48,9,16)
  rect(x+26,235,84,12,material)
  rect(x+98,247,12,26,material)
  rect(x+26,247,10,13,material)
  rect(x+8,260,34,15,6)
  if n==1:water(x,2600,307,246)
  if n in (2,3):water(x,2600,222,183)
  if n==2:rect(x+16,223,2,3,0)
 plug=[12+122*3+7,223,18,3]
 path=root/(label+'.u16')
 path.write_bytes(plane)
 cases.append(dict(label=label,file=path.name,material=material,reference_count=5800,count_water=7800,plug=plug,sha256=hashlib.sha256(plane).hexdigest()))
(root/'suite.json').write_text(json.dumps(cases,indent=2)+'\n',encoding='utf8')
