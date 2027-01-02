from pathlib import Path
import sys,json,hashlib,struct
raw,parent,dest=map(Path,sys.argv[1:])
p=json.loads(parent.read_text(encoding="utf-8"))
b=bytearray(raw.read_bytes())
digest=lambda v:hashlib.sha256(v).hexdigest()
assert digest(b)==p["baseline_sha256"]
def paint(patch):
 for x,y,w,h,m in patch:
  for yy in range(y,y+h):
   i=(yy*8192+x)*2
   b[i:i+w*2]=struct.pack("<H",m)*w
paint(p["rects"])
assert digest(b)==p["variant_sha256"]=="44fbb027a382e21054f1c40f97ae095fe2faee52332c0c983ee6fba06cfc446f"
before=bytes(b)
# Deliberate descent into an observation bay, then climb back to the vault threshold.
# Anchors are part of the Play floor; the hollow below is kept free of any actor helpers.
anchors=[(4610,321),(4660,321),(4736,313),(4770,313),(4820,321),(4880,321),(4938,313),(5030,313),(5065,316),(5086,315)]
patch=[]
for (x0,y0),(x1,y1) in zip(anchors,anchors[1:]):
 for x in range(x0,x1):
  y=y0+(y1-y0)*(x-x0)//(x1-x0)
  patch.extend([[x,y-18,1,18,0],[x,y,1,5,62]])
# Recess glazing and vault-side supports below the walking surface.
patch.extend([[4819,326,63,10,0],[4820,327,61,6,35],
              [4815,323,5,16,58],[4882,323,5,16,58],[4820,336,62,4,50]])
paint(patch)
change=sum(a!=c for a,c in zip(memoryview(before).cast("H"),memoryview(b).cast("H")))
out=dict(schema=1,extent=[8192,512],baseline_sha256=p["baseline_sha256"],prior_sha256=p["variant_sha256"],variant_sha256=digest(b),changed_cells=change,rects=p["rects"]+patch,addition=patch,staging=dict(p["staging"],acrobat_spawn=[5220,296]))
dest.write_text(json.dumps(out,separators=(",",":"))+"\n",encoding="utf-8")
print("PLAY",change,out["variant_sha256"])
