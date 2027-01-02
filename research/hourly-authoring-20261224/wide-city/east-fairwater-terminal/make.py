from pathlib import Path
from struct import pack
import hashlib,json,sys
sha=lambda b:hashlib.sha256(b).hexdigest()
raw=Path(sys.argv[1]).read_bytes(); parent=Path(sys.argv[2]); out=Path(sys.argv[3])
pin='9b2af2e11b021693c0608d18983bdecf73eeaf389b830bb108cb6dab8ee2727a'
prior='30b70ec235697d7c88be8fb6501ff85dbeb1ca55dc4d96c3e2f09b69251de022'
assert len(raw)==8192*512*2 and sha(raw)==pin
old=json.loads(parent.read_text(encoding='utf-8-sig')); assert old['variant_sha256']==prior
b=bytearray(raw)
def put(rows):
 for x,y,w,h,m in rows:
  assert 0<=x<x+w<=8192 and 0<=y<y+h<=512
  for ay in range(y,y+h):
   at=(ay*8192+x)*2;b[at:at+2*w]=pack('<H',m)*w
put(old['rects']); assert sha(b)==prior
before=bytes(b); a0=memoryview(before).cast('H')
assert all(a0[y*8192+x]==62 for x in range(7145,7150) for y in range(279,303))
r=[
 # Open the terminal's old far bumper only above the retained floor.
 [7137,279,13,44,0],[7150,323,405,7,62],[7150,330,405,5,58],
 # A readable upper control room, lookout and open east service drop.
 [7145,239,391,8,62],[7152,231,71,8,58],[7194,224,104,7,62],
 [7202,221,88,3,63],[7315,232,119,7,58],[7460,229,76,10,62],
 [7475,222,55,7,63],[7175,244,8,25,62],[7220,246,6,22,62],
 [7236,249,55,13,71],[7251,249,5,13,62],[7274,249,5,13,62],
 [7325,246,49,12,72],[7330,252,5,6,58],[7349,249,5,9,62],
 [7412,245,6,30,62],[7465,248,57,10,71],[7491,248,5,10,62],
 [7531,247,5,28,62],[7515,272,17,3,77],
 # A down-drop at the right edge; no Play span above liquid at this opening.
 [7593,266,6,203,62],[7158,359,7,111,62],[7158,465,442,6,62],
 [7165,397,428,68,3],
 # West/east berths protrude above the surface but don't interfere with float lane.
 [7164,360,35,6,62],[7164,366,7,24,58],[7179,365,9,5,53],
 [7550,365,43,6,62],[7568,371,8,20,58],[7570,365,18,4,76],
 [7366,335,6,29,62],[7360,360,18,5,53],[7363,365,12,4,77],
 [7275,335,5,19,62],[7269,353,17,5,63],
 [7448,335,5,21,62],[7442,355,17,5,63],
 # Feet and baffles below the active basin bottom.
 [7178,471,8,18,58],[7263,471,8,18,58],[7340,471,8,18,58],
 [7416,471,8,18,58],[7496,471,8,18,58],[7569,471,8,18,58],
]
assert all(7137<=x<x+w<=7600 and 221<=y<y+h<=490 for x,y,w,h,m in r)
put(r); a1=memoryview(b).cast('H')
assert all(a1[323*8192+x]==62 for x in range(7137,7555))
assert all(a1[y*8192+x]==0 for x in range(7555,7593) for y in range(285,350))
assert sum(1 for x in range(7165,7593) for y in range(397,465) if a1[y*8192+x]==3)==29104
count=sum(x!=y for x,y in zip(a0,a1))
j=dict(schema=1,extent=[8192,512],baseline_sha256=pin,prior_sha256=prior,variant_sha256=sha(b),edited_cells_since_freight=count,rects=old['rects']+r,addition=r,staging=old['staging'],guard_box=[7137,221,463,269],old_bumper_opening=[7137,279,13,44],water_charge=[7165,397,428,68],east_service_drop=[7555,285,38,65])
out.write_text(json.dumps(j,separators=(',',':'))+'\n',encoding='utf-8')
print('FAIRWATER',count,j['variant_sha256'])
