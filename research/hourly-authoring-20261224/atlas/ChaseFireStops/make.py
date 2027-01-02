"""Build editable masonry and timber chase fire-stop boards."""
from pathlib import Path
from struct import pack
import hashlib,json,sys
root=Path(sys.argv[1] if len(sys.argv)>1 else '.')
cases=[]
for label,stops,cut in [('MasonryFireStops',[43,44],True),('TimberFireStops',[81,86],False)]:
 mid=7
 plane=bytearray(512*512*2)
 def rect(x,y,w,h,m):
  assert 0<=x<x+w<=512 and 0<=y<y+h<=512
  for j in range(y,y+h):
   at=2*(j*512+x)
   plane[at:at+2*w]=pack('<H',m)*w
 for r in [(0,0,512,1),(0,511,512,1),(0,0,1,512),(511,0,1,512)]:rect(*r,1)
 for bay in range(4):
  x=12+122*bay
  for r in [(x,181,118,3),(x,324,118,4),(x,181,3,147),(x+115,181,3,147),(x+3,263,112,3),(x+18,311,46,5),(x+18,292,4,22),(x+60,292,4,22),(x+20,241,16,3),(x+57,241,18,3)]:
   rect(*r,28)
  rect(x+23,302,36,9,16)
  if bay!=3:rect(x+29,293,23,9,6)
  rect(x+36,263,21,3,stops[bay-1] if bay in (1,2) else 0)
  # Upper witness and two shallow receiving oil trays with the same inventory.
  rect(x+12,199,94,8,mid)
  rect(x+22,235,12,6,16)
  rect(x+59,235,14,6,16)
 file=root/(label+'.u16')
 file.write_bytes(plane)
 cases.append(dict(label=label,file=file.name,material=mid,reference_count=4*94*8,count_water=0,stops=stops,cut=cut,sha256=hashlib.sha256(plane).hexdigest()))
(root/'suite.json').write_text(json.dumps(cases,indent=2)+'\n',encoding='utf8')
