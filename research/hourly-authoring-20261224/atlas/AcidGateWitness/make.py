from pathlib import Path
import hashlib,json,struct,sys
out=Path(sys.argv[1]); rows=[]; arms={}
for name, mid in [('Copper',53),('ChemicalGlass',71),('MetalControl',28),('WallControl',1)]:
 for wet in (False,True):
  label=name+('Acid' if wet else 'Dry')
  b=bytearray(512*512*2)
  def rect(x,y,w,h,m):
   for yy in range(y,y+h):
    b[2*(yy*512+x):2*(yy*512+x+w)]=struct.pack('<H',m)*w
  rect(43,28,68,78,1);rect(47,32,60,70,0)
  rect(47,64,18,6,1);rect(89,64,18,6,1);rect(65,64,24,6,mid)
  if wet:rect(52,48,50,16,12)
  (out/(label+'.u16')).write_bytes(b)
  arms[label]=memoryview(b).cast('H')
  rows.append(dict(label=label,file=label+'.u16',sha256=hashlib.sha256(b).hexdigest(),material=mid,acid_start=800 if wet else 0))
def n(a,b):return sum(x!=y for x,y in zip(arms[a],arms[b],strict=True))
for name in ('Copper','ChemicalGlass','MetalControl','WallControl'):
 assert n(name+'Dry',name+'Acid')==800
 if name!='WallControl':
  for k in ('Dry','Acid'): assert n(name+k,'WallControl'+k)==144
(out/'suite.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8')

