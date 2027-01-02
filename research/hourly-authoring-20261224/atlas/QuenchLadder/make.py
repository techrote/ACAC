"""Build two stage Quench Ladder, a fictional thermal-material Workbench board."""
from pathlib import Path
from struct import pack
import hashlib,json,sys
root=Path(sys.argv[1] if len(sys.argv)>1 else '.')
spec=[]
for name,liner in [('GlassLadder',120),('TileLadder',70)]:
 plane=bytearray(512*512*2)
 def rect(x,y,w,h,m):
  assert 0<=x<x+w<=512 and 0<=y<y+h<=512
  for j in range(y,y+h):
   at=2*(j*512+x)
   plane[at:at+2*w]=pack('<H',m)*w
 for r in [(0,0,512,1),(0,511,512,1),(0,0,1,512),(511,0,1,512)]:rect(*r,1)
 for bay in range(4):
  x=12+122*bay
  # upper source hood, stepped chutes and a sealed lower viewing trough
  for r in [(x,182,118,4),(x,324,118,4),(x,182,4,146),(x+114,182,4,146),(x+4,253,110,4),(x+4,275,38,3),(x+76,275,38,3),(x+21,282,29,3),(x+68,282,29,3),(x+29,297,3,27),(x+87,297,3,27)]:
   rect(*r,28)
  if bay!=1: rect(x+45,253,28,4,0)
  rect(x+34,317,50,7,liner)
  # arm 2: hot but dry; arm 3: water over a cold liner
  if bay!=2: rect(x+42,236,34,12,3)
  if bay!=3: rect(x+35,305,48,12,8)
 file=root/(name+'.u16')
 file.write_bytes(plane)
 spec.append(dict(label=name,file=file.name,material=liner,reference_count=1400,count_water=1224,sha256=hashlib.sha256(plane).hexdigest()))
(root/'suite.json').write_text(json.dumps(spec,indent=2)+'\n',encoding='utf8')
