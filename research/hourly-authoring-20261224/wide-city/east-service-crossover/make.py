from pathlib import Path
from struct import pack
import hashlib,json,sys
sha=lambda b:hashlib.sha256(b).hexdigest()
raw=Path(sys.argv[1]).read_bytes()
parent=Path(sys.argv[2])
target=Path(sys.argv[3])
J=lambda p:json.loads(p.read_text(encoding='utf-8-sig'))
pin='9b2af2e11b021693c0608d18983bdecf73eeaf389b830bb108cb6dab8ee2727a'
prior='e55121b2e4abd42344abf2383ed65ef85d89e3e47edea160f755569395890d41'
assert len(raw)==8192*512*2 and sha(raw)==pin
doc=J(parent); assert doc['variant_sha256']==prior
b=bytearray(raw)
def apply(rects):
 for x,y,w,h,m in rects:
  assert 0<=x<x+w<=8192 and 0<=y<y+h<=512
  for ay in range(y,y+h):
   at=(ay*8192+x)*2;b[at:at+w*2]=pack('<H',m)*w
apply(doc['rects']); assert sha(b)==prior
before=bytes(b)
r=[
 # Only remodel airspace; the swept lower deck itself remains byte-identical.
 [6441,150,414,167,0],
 # Lift-head enclosures and two structural block rooms carried on an overhead bridge.
 [6460,154,383,7,62],[6465,150,43,4,63],[6801,150,46,4,63],
 [6481,163,5,93,62],[6531,161,5,22,62],[6782,161,5,22,62],
 [6838,162,5,92,62],[6480,255,10,6,53],[6837,254,7,6,53],
 [6537,238,244,7,62],[6537,245,244,4,58],
 [6542,249,6,12,62],[6771,249,6,12,62],
 [6564,158,88,10,62],[6568,169,80,10,71],
 [6611,165,8,15,62],[6571,181,27,3,53],[6631,181,16,3,53],
 [6656,162,70,7,62],[6659,171,63,11,70],[6662,181,18,4,76],
 [6707,180,15,5,76],[6734,164,54,8,63],
 [6740,173,43,9,71],[6753,174,4,10,62],
 # Beams, lock-boxes and braces have visible attachment under the upper deck.
 [6561,248,62,5,62],[6566,253,10,7,53],[6606,253,10,7,53],
 [6644,250,45,5,62],[6651,254,25,6,63],[6657,260,9,4,76],
 [6721,250,23,8,62],[6748,249,19,5,58],
 [6477,265,5,10,63],[6840,266,5,9,63],
 [6486,270,12,4,76],[6822,269,13,4,76],
]
assert all(6441<=x<x+w<=6855 and 150<=y<y+h<=317 for x,y,w,h,m in r)
apply(r); bv=memoryview(before).cast('H'); cv=memoryview(b).cast('H')
added=sum(k!=v for k,v in zip(bv,cv))
assert not any(bv[y*8192+x]!=cv[y*8192+x] for y in range(317,512) for x in range(6441,6855))
# Aperture/clearance guards refer to actual committed material cells.
def empty(x0,y0,x1,y1):
 return all(cv[y*8192+x]==0 for y in range(y0,y1) for x in range(x0,x1))
assert empty(6490,183,6528,263) and empty(6794,183,6837,263)
assert empty(6537,185,6781,237) and empty(6490,276,6837,316)
out=dict(schema=1,extent=[8192,512],baseline_sha256=pin,prior_sha256=prior,variant_sha256=sha(b),edited_cells_since_decant=added,rects=doc['rects']+r,addition=r,staging=doc['staging'],guard_box=[6441,150,414,167],openings={'west':[6490,183,38,80],'east':[6794,183,43,80],'upper':[6537,185,244,52],'lower':[6490,276,347,40]})
target.write_text(json.dumps(out,separators=(',',':'))+'\n',encoding='utf-8')
print('EAST CROSSOVER',added,sha(b))
