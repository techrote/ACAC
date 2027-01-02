from pathlib import Path
import hashlib,json,sys
from array import array
base,parent_path,out_path=map(Path,sys.argv[1:])
sha=lambda s:hashlib.sha256(s).hexdigest()
original=base.read_bytes()
parent=json.loads(parent_path.read_text(encoding='utf-8-sig'))
pin='9b2af2e11b021693c0608d18983bdecf73eeaf389b830bb108cb6dab8ee2727a'
prior='5d7af275dd99ddb9ae4af62a62febd7b771ea41a5be00fc94c3983d4a589422d'
assert len(original)==8192*512*2 and sha(original)==pin and parent['variant_sha256']==prior
cells=array('H');cells.frombytes(original);assert sys.byteorder=='little'
def apply(r):
 for x,y,w,h,m in r:
  assert 0<=x<x+w<=8192 and 0<=y<y+h<=512
  row=array('H',[m])*w
  for j in range(y,y+h):cells[j*8192+x:j*8192+x+w]=row
apply(parent['rects'])
old=cells[:]
assert sha(old.tobytes())==prior
r=[
 # Cut both deck openings through the existing steel stop, above sealed sump.
 [7928,295,8,70,0],[7880,287,8,20,0],
 # New pressure-exchange terminal on the original lower utility grade.
 [7936,365,211,8,62],[7936,373,211,6,58],[7936,379,211,3,71],
 [7955,382,10,38,58],[8002,382,10,49,58],[8055,382,10,62,58],
 [8125,382,12,63,58],[7948,420,21,7,62],[8000,430,20,7,62],
 [8054,441,84,7,62],
 # East return room roof and freight stop: tall clear floor and daylit slot.
 [7936,275,46,7,62],[7982,265,68,10,58],[8050,251,89,11,62],
 [8139,251,8,123,62],[7962,282,7,17,62],[8001,275,7,27,62],
 [8013,275,61,5,71],[8037,280,7,16,69],[8069,262,8,40,62],
 [8077,270,42,5,72],[8120,262,7,44,62],
 [8080,288,28,6,69],[8089,294,11,9,53],[8107,284,16,5,76],
 # Twin inspection stairs; walk beneath the raised catwalk on the lower road.
 [7721,350,26,4,62],[7747,336,26,5,62],
 [7773,324,91,5,62],[7882,324,113,5,62],
 [7995,336,26,5,62],[8021,349,26,4,62],
 # Underhung cable liners stop at the access gap; no fake walkable surfaces.
 [7780,329,84,2,71],[7882,329,106,2,71],
 [7793,331,5,10,69],[7830,331,5,7,53],[7894,331,4,7,69],
 [7950,331,4,10,53],[7980,331,4,12,69],
]
assert all(7721<=x<x+w<=8147 and 251<=y<y+h<=448 for x,y,w,h,m in r)
apply(r)
assert all(cells[8192*y+x]==old[8192*y+x] for y in range(365,489) for x in range(7555,7936))
assert all(cells[8192*y+x]==old[8192*y+x] for y in range(251,489) for x in range(7510,7721))
changes=sum(a!=b for a,b in zip(cells,old))
data=dict(schema=1,extent=[8192,512],baseline_sha256=pin,prior_sha256=prior,variant_sha256=sha(cells.tobytes()),edited_cells_since_pump_gallery=changes,rects=parent['rects']+r,addition=r,staging=parent['staging'],guard_box=[7721,251,426,197],lower_grade_y=365,upper_grade_y=324,upper_grate_gap=[7864,7882])
out_path.write_text(json.dumps(data,separators=(',',':'))+'\n',encoding='utf-8')
print(changes,data['variant_sha256'])



