from pathlib import Path
from array import array
import hashlib,json,sys
base,recipe,out=map(Path,sys.argv[1:])
digest=lambda b:hashlib.sha256(b).hexdigest()
b=base.read_bytes()
p=json.loads(recipe.read_text(encoding='utf-8-sig'))
pin='9b2af2e11b021693c0608d18983bdecf73eeaf389b830bb108cb6dab8ee2727a'
prior='b3d27bc3ce84e49ed12d227e2d07d7c684995652a11e5ba47a1708fafc619424'
assert sys.byteorder=='little' and len(b)==8192*512*2 and digest(b)==pin and p['variant_sha256']==prior
a=array('H'); a.frombytes(b)
def apply(rects):
 for x,y,w,h,v in rects:
  assert 0<=x<x+w<=8192 and 0<=y<y+h<=512
  row=array('H',[v])*w
  for yy in range(y,y+h):a[yy*8192+x:yy*8192+x+w]=row
apply(p['rects'])
old=a[:]
assert digest(a.tobytes())==prior
r=[
 [8078,267,58,48,0], [8078,268,58,6,58],
 [8078,274,5,41,62],[8131,274,5,41,62],
 [8083,308,48,7,62],[8083,286,48,22,3],
 [8110,308,18,7,76],[8078,274,5,6,76],[8131,274,5,6,76],
 [8072,264,7,12,58],[8135,263,7,12,58],
 [8104,324,4,41,62],[8104,361,27,4,71],
 [8092,365,39,17,62],[8108,361,16,21,76],
 [8092,382,39,57,0],[8087,382,5,60,62],[8131,382,5,60,62],
 [8087,439,49,7,62],[8092,438,39,1,71],
 [8104,324,4,3,76],[8126,343,5,3,76]
]
assert all(8072<=x<x+w<=8142 and 263<=y<y+h<=446 for x,y,w,h,v in r)
apply(r)
count=sum(x!=y for x,y in zip(old,a))
v=dict(p,prior_sha256=prior,variant_sha256=digest(a.tobytes()),rects=p['rects']+r,addition=r,changed_cells=count,guard_box=[8072,263,70,183],upper_plug=[8110,308,18,7],lower_plug=[8108,361,16,21])
out.write_text(json.dumps(v,separators=(',',':'))+'\n',encoding='utf-8')
print(count,v['variant_sha256'])
