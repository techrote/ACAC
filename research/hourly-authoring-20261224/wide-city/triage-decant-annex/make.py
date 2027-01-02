from pathlib import Path
from struct import pack
import hashlib,json,sys
sha=lambda b:hashlib.sha256(b).hexdigest()
raw=Path(sys.argv[1]).read_bytes(); parent=Path(sys.argv[2]); output=Path(sys.argv[3])
pin='9b2af2e11b021693c0608d18983bdecf73eeaf389b830bb108cb6dab8ee2727a'
prior='a87ae94c0b4daa41757f4e091acc3c9aa69020215cd57a17ca4655fc588985b3'
assert len(raw)==8192*512*2 and sha(raw)==pin
doc=json.loads(parent.read_text(encoding='utf-8-sig')); assert doc['variant_sha256']==prior
b=bytearray(raw)
def apply(rects):
 for x,y,w,h,m in rects:
  assert 0<=x<x+w<=8192 and 0<=y<y+h<=512
  for ay in range(y,y+h):
   at=(ay*8192+x)*2;b[at:at+w*2]=pack('<H',m)*w
apply(doc['rects']); assert sha(b)==prior
before=bytes(b)
r=[[6078,278,363,91,0],[6110,370,315,80,0]]
# Link the preserved 323-cell landings without small meshed risers. The
# under-deck machinery and catch pit create the separate depth change.
for x in range(6078,6441):
 y=323
 r += [[x,y,1,6,62], [x,y+6,1,3,58]]
r += [
 [6084,265,352,7,62], [6084,272,352,4,58],
 [6090,251,87,8,62],[6096,247,77,4,58],[6102,276,6,10,62],
 [6170,251,5,32,62],[6184,278,6,11,62],[6184,284,15,5,53],
 [6202,258,97,7,62],[6210,250,79,8,58],[6215,253,54,3,76],
 [6307,276,6,13,62],[6300,285,13,4,53],
 [6324,258,93,7,62],[6331,248,77,10,58],[6408,276,6,12,62],
 [6340,252,55,3,76],[6342,277,18,4,53],[6365,277,18,4,53],
 # Lower receiver enclosure and sluice; cut copper cap at y394 when paused.
 [6197,368,5,54,62],[6299,368,5,54,62],[6197,418,107,5,62],
 [6202,394,96,5,62],[6213,374,28,20,3],[6241,367,7,27,62],
 [6218,394,16,5,53],[6216,399,3,16,62],[6236,399,3,16,62],
 [6252,374,34,3,58],[6252,383,34,3,58],
 # Repeating footholds under the sloped framing, not loose decoration.
 [6114,362,6,54,62],[6141,373,6,44,62],[6169,378,6,41,62],
 [6330,374,6,40,62],[6360,364,6,53,62],[6390,358,6,55,62],
 [6111,414,65,6,58],[6327,411,72,6,58]
]
assert all(6078<=x<x+w<=6441 and 240<=y<y+h<=450 for x,y,w,h,m in r)
apply(r)
changed=sum(a!=c for a,c in zip(memoryview(before).cast('H'),memoryview(b).cast('H')))
out=dict(schema=1,extent=[8192,512],baseline_sha256=pin,prior_sha256=prior,variant_sha256=sha(b),edited_cells_since_intake=changed,rects=doc['rects']+r,addition=r,staging=doc['staging'],guard_box=[6078,240,363,210],cap=[6218,394,16,5])
output.write_text(json.dumps(out,separators=(',',':'))+'\n',encoding='utf-8')
print('DECANT',changed,sha(b))
