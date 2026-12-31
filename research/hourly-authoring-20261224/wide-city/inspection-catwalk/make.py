from pathlib import Path
from hashlib import sha256
import json, struct, sys
p=Path(__file__).resolve().parent
oldfile=Path(sys.argv[1]); payload=oldfile.read_bytes(); ver,m,n=struct.unpack_from('<III',payload,8); meta=json.loads(payload[52:52+m]); raw=payload[52+m:]
assert ver==2 and len(raw)==8192*512*3 and sha256(raw).hexdigest()==meta['sha256']=='260bbec8e00a0d2312e80d23991960dd597cc2e5d28e629818a5d7fe89cce542'
assert len(meta['starting_setup']['actors'])==6
W=8192; b=bytearray(raw); rects=[]
def box(x,y,w,h,v):
 assert 5740<=x and x+w<=5912 and 267<=y and y+h<=309
 for j in range(y,y+h):
  for i in range(x,x+w):
   k=(j*W+i)*3
   assert raw[k:k+3]==b'\x00\x00\x00',('occupied authoring region',i,j,int.from_bytes(raw[k:k+2],'little'))
   b[k:k+3]=v.to_bytes(2,'little')+b'\x00'
 rects.append([x,y,w,h,v])
# Raised inspection catwalk spans over existing uninterrupted service slope.
# Sloping seam ends and inspection slots retain direct lower passage and drop return.
box(5740,300,172,6,62)
# Hanging ribs only above travel clearance; underside inspection detail remains well above lower actors.
# No overhead free-floating trim: preserve jumping clearance.
# Material panels along floor underside to visually signal bays, still above main route.
for x in [5770,5806,5842,5878]:box(x,306,9,3,50)
# Write scoped durable recipe, not full plane, and local exact fixtures.
delta={'schema':'bounded-play-schema2','extent':[8192,512],'parent_sha256':meta['sha256'],'target_sha256':sha256(b).hexdigest(),'guard':[5740,267,172,42],'rects':rects,'unchanged_parent_cells':True}
(p/'route-recipe.json').write_text(json.dumps(delta,indent=2)+'\n',encoding='utf8')
for name,plane in [('candidate',b),('stock',raw)]:
 (p/(name+'.play')).write_bytes(plane)
 local=dict(meta,sha256=sha256(plane).hexdigest())
 (p/(name+'-setup.json')).write_text(json.dumps(local,separators=(',',':')),encoding='utf8')
print(delta)

