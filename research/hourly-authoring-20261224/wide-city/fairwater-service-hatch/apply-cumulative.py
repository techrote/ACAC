from array import array
from pathlib import Path
import hashlib,json,sys
src,manifest,dst=map(Path,sys.argv[1:])
raw=src.read_bytes();d=json.loads(manifest.read_text(encoding='utf-8-sig'))
def sha(b):return hashlib.sha256(b).hexdigest()
w,h=d['extent']
assert sys.byteorder=='little' and len(raw)==w*h*2 and sha(raw)==d['from_through_gallery_sha256']
a=array('H');a.frombytes(raw)
for s in d['steps']:
 assert sha(a.tobytes())==s['prior']
 x0,y0,sx,sy=s['guard'];count=0;seen=set()
 for x,y,n,old,new in s['row_runs']:
  assert n>0 and x0<=x<x+n<=x0+sx and y0<=y<y0+sy and old!=new and old!=3
  if new==3:assert s['label']=='Catch Bay' and 7694<=x<x+n<=7722 and 404<=y<417
  u=y*w+x;v=u+n
  assert all(off not in seen for off in range(u,v)) and all(c==old for c in a[u:v])
  seen.update(range(u,v));a[u:v]=array('H',[new])*n;count+=n
 assert count==s['count'] and sha(a.tobytes())==s['target']
b=a.tobytes();assert sha(b)==d['target_sha256']
dst.write_bytes(b)

