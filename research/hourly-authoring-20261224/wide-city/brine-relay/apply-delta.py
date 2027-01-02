from pathlib import Path
from hashlib import sha256
import json,struct,sys
src,manifest,dst=map(Path,sys.argv[1:])
r=src.read_bytes(); v,m,n=struct.unpack_from('<III',r,8); meta=json.loads(r[52:52+m]); raw=r[52+m:]
d=json.loads(manifest.read_text())
assert r[:8]==b'CYSFLAT\0' and v==2 and n==len(raw)==8192*512*3
assert sha256(raw).hexdigest()==meta['sha256']==d['parent_schema2_sha256']
assert not any(raw[2::3])
u16=bytearray(8192*512*2);u16[0::2]=raw[0::3];u16[1::2]=raw[1::3]
assert sha256(u16).hexdigest()==d['immediate_parent_sha256']
x0,y0,w,h=d['guard']; out=bytearray(raw)
assert len({(x,y) for x,y,old,new in d['cells']})==len(d['cells'])
for x,y,old,new in d['cells']:
 assert x0<=x<x0+w and y0<=y<y0+h
 i=(y*8192+x)*3
 assert int.from_bytes(out[i:i+2],'little')==old and out[i+2]==0
 out[i:i+2]=new.to_bytes(2,'little')
assert sha256(out).hexdigest()==d['target_schema2_sha256']
u16[0::2]=out[0::3];u16[1::2]=out[1::3]
assert sha256(u16).hexdigest()==d['target_sha256']
with dst.with_suffix('.play').open('xb') as f:f.write(out)
with dst.with_name(dst.name+'-setup.json').open('x') as f:json.dump(dict(meta,sha256=d['target_schema2_sha256']),f,separators=(',',':'))
print(d['target_schema2_sha256'])
