from array import array
from pathlib import Path
import hashlib,json,sys
src,manifest,dst=map(Path,sys.argv[1:])
raw=src.read_bytes();d=json.loads(manifest.read_text(encoding='utf-8-sig'))
def sha(x):return hashlib.sha256(x).hexdigest()
assert sys.byteorder=='little' and len(raw)==8192*512*2 and sha(raw)==d['immediate_parent_sha256']
plane=array('H');plane.frombytes(raw)
x0,y0,w,h=d['guard']
assert len({(x,y) for x,y,old,new in d['cells']})==len(d['cells'])
for x,y,old,new in d['cells']:
 assert x0<=x<x0+w and y0<=y<y0+h
 i=y*8192+x
 assert plane[i]==old and new in (0,49,50,53,62,63,65,68,69,71,72,74,77,79,80,119,122,161)
 if old: assert (1394<=x<1512 and 234<=y<347) or (1494<=x<1500 and 347<=y<355 and old==122 and new==0)
 plane[i]=new
final=plane.tobytes();assert sha(final)==d['target_sha256']
with dst.open("xb") as output: output.write(final)


