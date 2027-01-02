"""Create editable Quench Manifold boards; all material IDs are the pinned Workbench catalogue."""
from pathlib import Path
from struct import pack
import hashlib,json,sys
root=Path(sys.argv[1] if len(sys.argv)>1 else '.')
spec=[]
for name,liner in [('BasaltManifold',100),('ObsidianManifold',101)]:
 plane=bytearray(512*512*2)
 def rect(x,y,w,h,m):
  for j in range(y,y+h):
   at=2*(j*512+x)
   plane[at:at+2*w]=pack('<H',m)*w
 for r in [(0,0,512,1),(0,511,512,1),(0,0,1,512),(511,0,1,512)]:rect(*r,1)
 for bay in range(4):
  x=12+122*bay
  for r in [(x,182,118,4),(x,324,118,4),(x,182,4,146),(x+114,182,4,146),(x+4,247,110,4),(x+41,230,36,3),(x+41,249,3,18),(x+74,249,3,18),(x+10,211,19,3),(x+89,211,19,3),(x+9,286,29,4),(x+80,286,29,4),(x+27,297,4,25),(x+87,297,4,25)]:
   rect(*r,28)
  rect(x+31,317,56,7,liner)
  if bay!=1: rect(x+44,247,30,4,0)
  if bay!=3: rect(x+38,307,42,10,8)
  if bay!=2: rect(x+41,271,36,8,3)
 file=root/(name+'.u16');file.write_bytes(plane)
 spec.append(dict(label=name,file=file.name,material=liner,reference_count=1568,count_water=864,sha256=hashlib.sha256(plane).hexdigest()))
(root/'suite.json').write_text(json.dumps(spec,indent=2)+'\n',encoding='utf-8')
