from pathlib import Path
from struct import pack
import hashlib,json,sys
sha=lambda b:hashlib.sha256(b).hexdigest()
raw=Path(sys.argv[1]).read_bytes(); parent=Path(sys.argv[2]); out=Path(sys.argv[3])
pin='9b2af2e11b021693c0608d18983bdecf73eeaf389b830bb108cb6dab8ee2727a'
prior='8efa07310f3ef7d5464d062e3621f019f8aa9f4bcd20d0cea8193044c794c5b5'
assert len(raw)==8192*512*2 and sha(raw)==pin
old=json.loads(parent.read_text(encoding='utf-8-sig'));assert old['variant_sha256']==prior
b=bytearray(raw)
def put(rows):
 for x,y,w,h,m in rows:
  assert 0<=x<x+w<=8192 and 0<=y<y+h<=512
  for j in range(y,y+h):
   at=(j*8192+x)*2;b[at:at+2*w]=pack('<H',m)*w
put(old['rects']);assert sha(b)==prior
before=bytes(b);a0=memoryview(before).cast('H')
gate=(7593,414,6,28)
assert all(a0[y*8192+x]==62 for y in range(gate[1],gate[1]+gate[3]) for x in range(gate[0],gate[0]+gate[2]))
r=[
 # Fairwater's old open drop gets a stepped dry stop, not a new upper floor.
 [7593,302,6,62,0],[7555,338,18,9,62],[7573,351,17,9,62],
 [7590,365,338,7,62],[7599,372,329,5,58],
 # Dry pump hall with a viewing slit, trusses, hanging gear, and an eastern stop.
 [7600,276,56,7,58],[7656,266,103,8,62],[7759,255,137,10,62],[7896,267,36,17,58],
 [7616,283,7,22,62],[7650,274,6,31,62],[7662,274,91,6,71],
 [7678,280,7,33,62],[7705,280,12,17,69],[7697,297,28,7,53],
 [7733,280,5,18,62],[7750,274,9,35,62],[7768,265,37,5,72],
 [7805,265,6,45,62],[7814,271,61,6,71],[7837,277,6,20,62],
 [7797,302,35,8,76],[7880,265,8,42,62],[7896,295,27,8,53],
 [7908,299,6,13,77],[7928,270,8,198,62],
 # Secondary catch basin separated by Fairwater's unchanged physical wet wall.
 [7599,465,337,7,62],[7618,472,10,17,58],[7704,472,10,17,58],
 [7805,472,10,17,58],[7894,472,10,17,58],
 [7665,378,6,30,62],[7660,405,16,6,69],[7680,378,5,22,62],
 [7740,378,7,37,62],[7730,409,26,7,53],[7788,378,5,33,62],
 [7782,410,16,5,69],[7850,378,7,40,62],[7844,414,20,6,53],
 [7864,457,22,8,58],[7886,453,16,12,58],[7902,446,26,19,58],
]
assert all(7555<=x<x+w<=7936 and 255<=y<y+h<=489 for x,y,w,h,m in r)
put(r);a1=memoryview(b).cast('H')
assert all(a0[y*8192+x]==a1[y*8192+x] for x in range(7165,7593) for y in range(397,465))
assert all(a1[y*8192+x]==62 for y in range(gate[1],gate[1]+gate[3]) for x in range(gate[0],gate[0]+gate[2]))
count=sum(x!=y for x,y in zip(a0,a1))
j=dict(schema=1,extent=[8192,512],baseline_sha256=pin,prior_sha256=prior,variant_sha256=sha(b),edited_cells_since_fairwater=count,rects=old['rects']+r,addition=r,staging=old['staging'],guard_box=[7555,255,381,234],physical_release=list(gate),control_crop=[7588,396,340,69])
out.write_text(json.dumps(j,separators=(',',':'))+'\n',encoding='utf-8')
print('PUMP_GALLERY',count,j['variant_sha256'])
