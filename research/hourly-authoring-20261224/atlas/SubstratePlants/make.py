"""Matched dry substrate comparison in the CyberSand game."""
from pathlib import Path
from array import array
import hashlib,json,sys
p=Path(sys.argv[1]);p.mkdir(parents=True,exist_ok=True)
rows=[]
for name,m in [('BrambleShrub',175),('CarpetMoss',177),('MeadowGrass',173)]:
 for suffix,substrate in [('Earth',56),('Wall',1)]:
  label=name+suffix
  a=array('H',[0])*262144
  def rect(x,y,w,h,v):
   for j in range(y,y+h):a[j*512+x:j*512+x+w]=array('H',[v])*w
  rect(22,85,120,7,28)
  rect(22,56,4,29,28);rect(138,56,4,29,28)
  rect(28,79,108,6,substrate)
  for x in (52,69,86,103):rect(x,78,1,1,m)
  raw=a.tobytes()
  rows.append(dict(label=label,material=m,substrate=substrate,count_water=0,reference_count=4,file=label+'.u16',sha256=hashlib.sha256(raw).hexdigest()))
  (p/(label+'.u16')).write_bytes(raw)
(p/'suite.json').write_text(json.dumps(rows,indent=2)+'\n')

