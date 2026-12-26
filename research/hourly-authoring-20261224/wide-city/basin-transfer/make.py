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
assert sha(base)==p["variant_sha256"]=="21a5835f68e02745fd276cfca400038a2dbead868c1a99283519cf86c97a60b3"
before=bytes(base)
patch=[[4116,301,5,4,0]]
points=[(3240,308),(3267,308),(3320,307),(3470,277),(3590,277),(3755,326),(3985,326),(4042,319),(4116,305)]
for (x0,y0),(x1,y1) in zip(points,points[1:]):
 for x in range(x0,x1):
  y=y0+(y1-y0)*(x-x0)//(x1-x0)
  patch.append([x,y,1,min(4,330-y),62])
  if y+4<330: patch.append([x,y+4,1,min(3,326-y),58])
for x in [3288,3302,3500,3540,3570,3790,3870,3955,4000]:
 for (x0,y0),(x1,y1) in zip(points,points[1:]):
  if x0<=x<x1: y=y0+(y1-y0)*(x-x0)//(x1-x0)+4;break
 if y+3<=330: patch.extend([[x,y,12,2,50],[x+2,y+1,4,2,35]])
patch.extend([[3271,260,78,4,58],[3271,256,50,4,50],[3272,264,5,12,58],[3312,264,6,10,58],[3338,264,7,7,58],
 [3278,262,20,3,35],[3298,267,26,5,62],[3303,267,6,2,35],
 [3440,222,128,4,58],[3448,218,96,4,50],[3440,226,6,18,58],[3561,226,6,18,58],
 [3446,242,17,4,62],[3548,242,18,4,62],[3477,223,17,2,35],[3522,223,24,2,35]])
apply(patch)
n=sum(a!=b for a,b in zip(memoryview(before).cast("H"),memoryview(base).cast("H")))
out.write_text(json.dumps(dict(schema=1,extent=[8192,512],baseline_sha256=p["baseline_sha256"],
 parent_sha256=p["variant_sha256"],variant_sha256=sha(base),changed_cells=n,
 rects=p["rects"]+patch,addition=patch,staging=p["staging"]),separators=(",",":"))+"\n",encoding="utf-8")
print(n,sha(base))
