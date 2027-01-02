from pathlib import Path
import json,struct,hashlib,sys
src,parent,dest=map(Path,sys.argv[1:])
data=bytearray(src.read_bytes()); digest=lambda b:hashlib.sha256(b).hexdigest()
spec=json.loads(parent.read_text(encoding="utf-8"))
assert digest(data)==spec["baseline_sha256"]=="9b2af2e11b021693c0608d18983bdecf73eeaf389b830bb108cb6dab8ee2727a"
def paint(rects):
 for x,y,w,h,m in rects:
  row=struct.pack("<H",m)*w
  for yy in range(y,y+h):
   i=(yy*8192+x)*2
   data[i:i+w*2]=row
paint(spec["rects"])
before=bytes(data)
assert digest(before)==spec["variant_sha256"]=="870217f216aff7edee86a0c84dea8282b57196e807d8bfaf21df01a7014cb20a"
# A separate upper engine-service flyway. Leave the accepted foot tier alone.
r=[[5988,215,668,86,0],
   [5995,220,661,6,62],[5998,280,116,8,62],[6132,280,91,5,62],
   [6255,280,110,7,62],[6390,280,99,8,62],[6512,280,140,7,62],
   [6315,226,53,18,58],[6320,244,43,3,50],
   [6388,269,35,14,50],[6394,266,22,3,58],
   [6001,246,6,35,58],[6012,276,33,4,69],[6045,276,13,4,58],
   [6593,276,39,4,69],[6639,243,8,37,58]]
for x,y in [(6020,226),(6112,226),(6218,226),(6315,227),(6365,227),(6488,226),(6580,226),(6634,226)]:
 r.append([x,y,7,4,76]);r.append([x+2,y+4,3,2,69])
paint(r)
assert before[301*8192*2:]==data[301*8192*2:]
assert before[:215*8192*2]==data[:215*8192*2]
assert sum(a!=b for a,b in zip(memoryview(before).cast('H'),memoryview(data).cast('H')))>5000
out=dict(schema=1,extent=[8192,512],baseline_sha256=spec["baseline_sha256"],prior_sha256=spec["variant_sha256"],
         variant_sha256=digest(data),rects=spec["rects"]+r,addition=r, staging=dict(spec["staging"],drifter_bay=[6611,264]))
dest.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
print(out["variant_sha256"])
