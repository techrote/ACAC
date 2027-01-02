from pathlib import Path
import hashlib,json,struct,sys
raw,prior,dest=map(Path,sys.argv[1:])
base=bytearray(raw.read_bytes())
p=json.loads(prior.read_text(encoding="utf-8"))
def sha(data): return hashlib.sha256(data).hexdigest()
def apply(rects):
 for x,y,w,h,m in rects:
  for yy in range(y,y+h):
   at=(yy*8192+x)*2
   base[at:at+w*2]=struct.pack("<H",m)*w
assert sha(base)==p["baseline_sha256"]
apply(p["rects"])
assert sha(base)==p["variant_sha256"]=="89e183b81419d7fd24c2881cfed1cd80d4aad643da641aeada8b3e0354245726"
before=bytes(base)
# Two approaches to a service bay. A continuous walking route meets the existing gallery at x4630.
anchors=[(4447,327),(4458,327),(4518,344),(4558,344),(4624,321),(4639,321)]
patch=[]
for (x0,y0),(x1,y1) in zip(anchors,anchors[1:]):
 for x in range(x0,x1):
  y=y0+(y1-y0)*(x-x0)//(x1-x0)
  patch.extend([[x,299,1,y-299,0],[x,y,1,5,62],[x,y+5,1,2,58]])
# Below deck: framed, glazed gauge housings and short visible supports.
patch += [[4524,353,28,8,35],[4521,351,3,15,58],[4552,350,3,15,58],[4521,362,34,4,50],
          [4472,338,4,33,58],[4607,335,4,36,58],[4511,371,54,4,50]]
# Put two short contrasting strips immediately under the floor at the receiving platform edges.
patch += [[4521,349,8,2,50],[4547,349,8,2,50]]
# Above the route, the exposed loading portal ties into the existing copper district.
# The lintel stays at least 46 cells clear of the deck. The west wall opens on both faces.
patch += [[4437,228,198,12,58],[4446,222,180,6,50],[4441,240,13,47,58],
          [4454,243,19,8,62],[4454,250,11,9,58],[4454,259,5,9,58],
          [4619,240,16,47,58],[4604,243,15,8,62],[4610,251,9,12,58],
          [4457,229,32,5,62],[4585,229,41,5,62],
          [4511,224,39,12,50],[4519,228,7,3,35],[4535,228,7,3,35]]
# Footings rather than loose posts: frame the glass gauge and run the piers into a service plinth.
patch += [[4469,345,9,84,58],[4478,393,11,6,62],[4604,340,10,88,58],
          [4597,393,7,6,62],[4460,427,173,11,50],[4471,438,155,5,58],
          [4487,409,114,5,58],[4514,379,53,6,58],[4514,385,5,28,58],
          [4562,385,5,28,58],[4519,385,43,22,0],[4472,421,129,4,62]]
apply(patch)
n=sum(a!=b for a,b in zip(memoryview(before).cast("H"),memoryview(base).cast("H")))
out=dict(schema=1,extent=[8192,512],baseline_sha256=p["baseline_sha256"],prior_sha256=p["variant_sha256"],variant_sha256=sha(base),changed_cells=n,rects=p["rects"]+patch,addition=patch,staging=dict(p["staging"],acrobat_spawn=[4820,290]))
dest.write_text(json.dumps(out,separators=(",",":"))+"\n",encoding="utf-8")
print(n,out["variant_sha256"])
