from pathlib import Path
import hashlib,json,struct,sys
raw,parent,out=map(Path,sys.argv[1:])
base=bytearray(raw.read_bytes())
p=json.loads(parent.read_text(encoding="utf-8"))
def sha(data): return hashlib.sha256(data).hexdigest()
def apply(rects):
 for x,y,w,h,m in rects:
  for yy in range(y,y+h):
   at=(yy*8192+x)*2
   base[at:at+w*2]=struct.pack("<H",m)*w
assert sha(base)==p["baseline_sha256"]
apply(p["rects"])
assert sha(base)==p["variant_sha256"]=="1865da75340987cc0822baa26dbb3a277f4012302d57508d9cc702d5f1d89920"
before=bytes(base)
# The basin wall carries a dry gantry above the water, with a launch edge
# past the lookout and a gentle grade back into the Vault lower bay.
deck=[]
points=[(4116,305),(4230,305),(4310,310),(4382,310),(4447,327),(4451,327)]
for (x0,y0),(x1,y1) in zip(points,points[1:]):
 for x in range(x0,x1):
  y=y0+(y1-y0)*(x-x0)//(x1-x0)
  deck.extend([[x,y,1,6,62],[x,y+6,1,2,58]])
details=[
 [4116,313,114,5,50],[4131,318,8,99,58],[4195,318,8,86,58],[4257,317,8,70,58],
 [4297,318,9,50,58],[4132,411,38,7,62],[4195,398,32,8,62],[4254,380,32,8,62],
 [4116,301,5,4,50],[4128,306,12,2,35],[4151,306,22,2,35],[4184,306,12,2,35],
 [4190,230,161,5,58],[4202,224,138,6,50],[4190,235,8,23,58],[4343,235,8,23,58],
 [4200,235,10,8,62],[4332,235,10,8,62],[4267,224,13,11,35],
 [4198,257,12,3,35],[4331,257,12,3,35],[4268,235,12,16,58],
 [4255,246,39,8,62],[4263,251,23,5,35]]
details.extend([[4347,230,96,6,58],[4349,228,94,3,50],[4350,236,40,5,62],[4388,236,25,4,62],[4422,236,17,7,62],[4427,243,13,5,58],[4352,237,11,3,35],[4378,237,7,2,35]])
patch=deck+details
apply(patch)
n=sum(a!=b for a,b in zip(memoryview(before).cast("H"),memoryview(base).cast("H")))
out.write_text(json.dumps(dict(schema=1,extent=[8192,512],baseline_sha256=p["baseline_sha256"],
 parent_sha256=p["variant_sha256"],variant_sha256=sha(base),changed_cells=n,
 rects=p["rects"]+patch,addition=patch,staging=p["staging"]),separators=(",",":"))+"\n",encoding="utf-8")
print(n,sha(base))
