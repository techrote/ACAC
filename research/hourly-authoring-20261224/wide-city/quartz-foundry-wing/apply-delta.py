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
 assert plane[i]==old and new in (0,1,8,50,58,62,79,119)
 if old: assert old in (62,71) and new in (0,1,50,58)
 plane[i]=new
final=plane.tobytes();assert sha(final)==d['target_sha256']
with dst.open("xb") as output: output.write(final)



