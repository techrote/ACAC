"""Reconstruct the original decorative receiving throat against pinned inputs."""
from argparse import ArgumentParser
from pathlib import Path
import collections, hashlib, json, struct

parser=ArgumentParser(description=__doc__)
parser.add_argument('inputs',type=Path)
parser.add_argument('output',type=Path)
args=parser.parse_args()
src=args.inputs
mount=args.output
def sha(b):return hashlib.sha256(b).hexdigest()
pinned={'wide-play.u16':'9b2af2e11b021693c0608d18983bdecf73eeaf389b830bb108cb6dab8ee2727a','wide-play.json':'709b3264e3dca1ee00ca694f9629258577c3cf66d00f72895567cf84498b59f6','wide-room-band.json':'ff6ea49b1f63558cd9277c80e5804e384b291788fea7538ce46b82ae4a81b656','wide-east-rear.json':'f3e43f39add0aa49f4b87542f77e94af0f19a7b2edc3f2c6b39e5c54804672c1'}
data={n:(src/n).read_bytes() for n in pinned}
if {n:sha(b) for n,b in data.items()}!=pinned: raise ValueError("Input does not match the pinned Wide City snapshot")
name='wide-room-band.json';j=json.loads(data[name]); planes={z['id']:z for z in j['planes']}
def decode(rects):return {(4608+x+u,y+v):m for x,y,w,h,m in rects for u in range(w) for v in range(h)}
bg=planes['background'];before=decode(bg['rectangles']);locked=set(decode(planes['scripted']['rectangles']))|set(decode(planes['effects']['rectangles']))
art={}
def rect(x,y,w,h,m):
 for a in range(x,x+w):
  for b in range(y,y+h):art[a,b]=m
# Side elevation only. Dark back, nested returning shoulders, a single inlet sill.
# This is rear art, not a simulated chute or a replacement platform.
rect(6621,333,19,17,49)
rect(6622,334,17,15,72)
rect(6624,336,13,11,49)
rect(6626,338,11,7,27)
rect(6621,333,19,2,50)
rect(6621,335,2,14,54)
rect(6638,336,2,13,50)
rect(6622,349,17,2,50)
rect(6624,351,13,2,49)
rect(6626,353,9,1,49)
rect(6625,347,12,1,60)
rect(6627,346,8,1,50)
for x in (6623,6627,6631,6635):
 rect(x,334,1,1,54)
for x in (6627,6628,6635):
 rect(x,348,1,1,79)
rect(6620,334,1,16,50)
rect(6640,336,1,13,49)
assert all(6620<=x<6641 and 333<=y<354 and not struct.unpack_from('<H',data['wide-play.u16'],2*(8192*y+x))[0] and (x,y) not in locked and (x,y) not in before for x,y in art)
assert any((6619,y) in before for y in range(333,350))
rows=[]
for (x,y),m in sorted(art.items(),key=lambda pair:(pair[0][1],pair[0][0])):
 if rows and rows[-1][1]==y and rows[-1][4]==m and rows[-1][0]+rows[-1][2]==x-4608: rows[-1][2]+=1
 else:rows.append([x-4608,y,1,1,m])
bg['rectangles']+=rows;bg['revision']+=1
assert decode(bg['rectangles'])==before|art and len(bg['rectangles'])<=32768
b=(json.dumps(j,sort_keys=True,separators=(',',':'))+'\n').encode()
mount.mkdir(parents=True,exist_ok=False)
for n,raw in data.items():
 (mount/n).write_bytes(b if n==name else raw)
after={n:sha((mount/n).read_bytes()) for n in pinned}
assert after==pinned|{name:sha(b)}
print(json.dumps(dict(before=pinned,after=after,bounds=[6620,333,6641,354],cells=len(art),rectangles=len(rows),materials=collections.Counter(art.values())),sort_keys=True))
