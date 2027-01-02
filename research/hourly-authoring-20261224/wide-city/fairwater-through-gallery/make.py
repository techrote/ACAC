from pathlib import Path
from array import array
import hashlib,json,sys
base,recipe,out=map(Path,sys.argv[1:])
digest=lambda b:hashlib.sha256(b).hexdigest()
b=base.read_bytes()
p=json.loads(recipe.read_text(encoding='utf-8-sig'))
prior='601e6b38ce01ceac55493397e61dc68958a4258bb217d0f9f61e9dde2c8a7878'
assert sys.byteorder=='little' and len(b)==8192*512*2 and digest(b)==p['baseline_sha256'] and p['variant_sha256']==prior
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
 [7368,289,92,6,62], [7371,289,85,2,71], [7458,298,23,5,62], [7460,298,19,2,71],
 [7377,265,4,3,58], [7377,260,24,5,62], [7401,260,45,3,62],
 [7438,263,7,5,62], [7421,284,7,5,58], [7368,291,7,4,58],
 [7400,295,5,8,62],
 [7442,295,6,7,62],
 [7458,295,2,3,62]
]
assert all(7368<=x<x+w<=7481 and 260<=y<y+h<=303 for x,y,w,h,v in r)
assert all(old[y*8192+x] in (0,v) for xx,yy,w,h,v in r for y in range(yy,yy+h) for x in range(xx,xx+w))
apply(r)
count=sum(x!=y for x,y in zip(old,a))
v=dict(p,prior_sha256=prior,variant_sha256=digest(a.tobytes()),rects=p['rects']+r,addition=r,changed_cells=count,guard_box=[7368,260,113,43],gallery_floor=[7368,289,92,6],west_drop=[7368,289])
out.write_text(json.dumps(v,separators=(',',':'))+'\n',encoding='utf-8')
print(count,v['variant_sha256'])



