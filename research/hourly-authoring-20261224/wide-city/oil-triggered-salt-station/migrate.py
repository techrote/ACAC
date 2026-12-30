from pathlib import Path
from array import array
from hashlib import sha256
import json,struct,sys
# Old actual CYSFLAT named save, corresponding exact bounded delta, output base path.
src,delta,dst=map(Path,sys.argv[1:])
r=src.read_bytes();v,m,n=struct.unpack_from('<III',r,8)
old=r[52+m:];manifest=json.loads(r[52:52+m]);d=json.loads(delta.read_text())
assert r[:8]==b'CYSFLAT\0' and v==1 and n==len(old)==8192*512*2
assert sha256(old).hexdigest()==manifest['sha256']==d['immediate_parent_sha256']
assert not any(old[1::2]),'legacy finish present'
plane=array('H',old)
for x,y,a,b in d['cells']:
 idx=y*8192+x;assert plane[idx]==a
 plane[idx]=b
assert sha256(plane.tobytes()).hexdigest()==d['target_sha256']
raw=bytearray(len(plane)*3);s=plane.tobytes();raw[0::3]=s[::2];raw[1::3]=s[1::2]
meta=dict(manifest,format='cybersand-material-baseline-v2',version=2,encoding='uint16-le-finish8-row-major',byte_count=len(raw),sha256=sha256(raw).hexdigest())
assert meta['starting_setup']==manifest['starting_setup']
with dst.with_suffix('.play').open('xb') as f:f.write(raw)
with dst.with_name(dst.name+'-setup.json').open('x') as f:json.dump(meta,f,separators=(',',':'))
print(meta['sha256'])
