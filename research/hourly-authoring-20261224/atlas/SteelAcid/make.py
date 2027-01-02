"""Matched collector pockets in CyberSand, not real chemical measurements."""
from pathlib import Path
import hashlib,json,struct,sys
output=Path(sys.argv[1])
cases=[]
for name, mid in [('SteelPlate',62),('RustedSteel',65),('WallControl',1)]:
 for wet in (False,True):
  label=name+('Acid' if wet else 'Dry')
  b=bytearray(512*512*2)
  def rect(x,y,w,h,m):
   for yy in range(y,y+h):
    b[2*(yy*512+x):2*(yy*512+x+w)]=struct.pack('<H',m)*w
  rect(43,28,68,78,1);rect(47,32,60,70,0)
  rect(65,64,24,6,mid)
  rect(47,64,18,6,1);rect(89,64,18,6,1)
  if wet:rect(52,48,50,16,12)
  name1=label+'.u16'
  (output/name1).write_bytes(b)
  # Plain Wall also forms the fixture itself, so its initial total is not 144.
  count=sum(n[0]==mid for n in struct.iter_unpack('<H',b))
  cases.append(dict(label=label,file=name1,sha256=hashlib.sha256(b).hexdigest(),material=mid,reference_count=count,count_water=0,acid_start=800 if wet else 0))
(output/'suite.json').write_text(json.dumps(cases,indent=2)+'\n',encoding='utf-8')
