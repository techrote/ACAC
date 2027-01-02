from pathlib import Path
from struct import pack
import hashlib,json,sys

out=Path(sys.argv[1])
above = sys.argv[2] == "top"
rows=[]
w=512
for name,mid in [('Cardboard',93),('Cedar',89),(('OilCheck',16) if above else ('WoodControl',7)),('WallControl',1)]:
 for lit in (False,True):
  label=name+('Fire' if lit else 'Cold')
  b=bytearray(w*w*2)
  def rect(x,y,width,height,m):
   for yy in range(y,y+height):
    i=2*(yy*w+x)
    b[i:i+2*width]=pack('<H',m)*width
  # Open-topped, nonreacting pockets. A narrow strip contacts the wall lining at the floor.
  rect(46,38,3,54,1);rect(102,38,3,54,1);rect(46,89,59,3,1)
  rect(58,72,32,12,mid)
  if lit:rect(58,67 if above else 84,32,5,6)
  path=out/(label+'.u16')
  path.write_bytes(b)
  rows.append(dict(label=label,file=path.name,sha256=hashlib.sha256(b).hexdigest(),material=mid,fire_start=160 if lit else 0))
(out/'suite.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8')
