from pathlib import Path
from struct import pack
import hashlib,json,sys
sha=lambda b:hashlib.sha256(b).hexdigest()
raw=Path(sys.argv[1]).read_bytes(); parent=Path(sys.argv[2]); target=Path(sys.argv[3])
pin='9b2af2e11b021693c0608d18983bdecf73eeaf389b830bb108cb6dab8ee2727a'
prior='04351a2278d5a35055ece33720de1b9de43b942a4c41d2db9505eb3db0b6d0cc'
assert len(raw)==8192*512*2 and sha(raw)==pin
doc=json.loads(parent.read_text(encoding='utf-8-sig')); assert doc['variant_sha256']==prior
b=bytearray(raw)
def apply(rects):
 for x,y,w,h,m in rects:
  assert 0<=x<x+w<=8192 and 0<=y<y+h<=512
  for ay in range(y,y+h):
   at=(ay*8192+x)*2;b[at:at+w*2]=pack('<H',m)*w
apply(doc['rects']); assert sha(b)==prior
before=bytes(b); v0=memoryview(before).cast('H')
assert all(v0[y*8192+x]==62 for y in range(317,323) for x in range(6815,6818))
assert all(v0[323*8192+x]==0 for x in range(6818,7150))
r=[
 [6815,317,3,6,0],
 # Extend the original flush deck, then build a supported overhead return roof.
 [6818,323,332,7,62],[6820,330,330,4,58],
 [6838,235,310,7,62],[6854,229,37,6,58],[6901,223,56,12,62],
 [6907,217,44,6,63],[6965,228,93,7,58],[7093,223,55,12,62],
 [7101,217,40,6,63],[6848,242,6,19,62],[6889,242,7,21,62],
 [6921,242,64,7,62],[6930,249,48,8,58],[6937,257,35,11,62],
 # A real solid closure with a retained lintel. Clear only gate below y279.
 [6946,268,5,11,62],[6946,279,5,44,53],
 [6935,264,11,4,76],[6951,264,11,4,76],[6938,270,6,4,77],[6952,270,6,4,77],
 [6872,245,16,6,71],[6899,246,15,6,71],[6983,244,57,10,72],
 [6998,247,5,7,62],[7017,247,5,7,62],[7034,247,5,7,62],
 [7068,243,35,11,70],[7083,246,6,8,62],[7120,246,19,8,71],
 # Far turnaround bumper, lower hangers, and two inset under-deck bays.
 [7145,254,5,76,62],[7137,303,8,19,58],
 [6855,334,6,57,62],[6891,334,7,45,62],[6944,334,10,55,62],
 [6981,334,6,44,62],[7036,334,8,59,62],[7090,334,8,48,62],[7138,334,8,52,62],
 [6855,386,99,5,58],[6944,384,100,5,58],[7036,387,110,5,58],
 [6864,356,21,8,63],[6909,359,26,5,53],[6962,347,15,7,71],
 [7003,356,28,8,63],[7055,348,21,4,53],[7111,355,22,7,71],
 # Hanging lights connect to the underside rather than floating in the bays.
 [6873,334,3,22,62],[6920,334,3,25,62],[6967,334,3,13,62],
 [7016,334,3,22,62],[7062,334,3,14,62],[7121,334,3,21,62],
 [6870,352,10,4,58],[6916,355,10,4,58],[6964,344,10,3,58],
 [7012,353,10,3,58],[7058,345,10,3,58],[7118,352,9,3,58],
 [7145,242,5,15,62],
 [6844,318,14,3,76],[6865,318,10,3,76],
]
# Keep the walking surface free of near-floor signs.
r=[q for q in r if not (q[-1]==76 and q[1]==318)]
assert all(6815<=x<x+w<=7150 and 217<=y<y+h<=393 for x,y,w,h,m in r)
apply(r); v1=memoryview(b).cast('H')
assert all(v1[323*8192+x]==62 for x in range(6815,7150))
assert all(v1[y*8192+x]==0 for y in range(289,323) for x in range(6830,7096) if not 6946<=x<6951)
assert all(v1[y*8192+x]==53 for y in range(279,323) for x in range(6946,6951))
count=sum(x!=y for x,y in zip(v0,v1))
j=dict(schema=1,extent=[8192,512],baseline_sha256=pin,prior_sha256=prior,variant_sha256=sha(b),edited_cells_since_crossover=count,rects=doc['rects']+r,addition=r,staging=doc['staging'],guard_box=[6815,217,335,176],historic_stop_removed=[6815,317,3,6],opening=[6946,279,5,44],lintel=[6946,268,5,11],east_target=[7105,316])
target.write_text(json.dumps(j,separators=(',',':'))+'\n',encoding='utf-8')
print('EAST FREIGHT',count,j['variant_sha256'])
