import json, hashlib, struct
from pathlib import Path
def read(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))[0]
a=read('receipts.json'); b=read('Render/visual-run-receipts.json')
for key in a:
 if key!='saved_path': assert a[key]==b[key],key
raw=Path('RootLining.u16').read_bytes()
assert hashlib.sha256(raw).hexdigest()==a['input_sha256']
assert hashlib.sha256(b''.join(struct.pack('<I',i) for i, in struct.iter_unpack('<H',raw))).hexdigest()==a['initial_full_material_sha256']==a['reset_full_material_sha256']
assert a['reads'][1]['bridges']==[True]*4 and a['reads'][-1]['bridges']==[True,False,True,False]
assert a['reads'][-1]['seam'][3]=={'1':66}
frames={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in Path('Render').glob('*.png')}
assert len(frames)==6
assert 'GTX 1650 SUPER' in Path('Render/native-render.log').read_text(errors='replace')
v=dict(source='047a8d743f8f362712f8b4ebbdf8de6c606a5ba2',native='25f089c088e498fdfad94d604be3e2841da92f332f252ad51f980c273cf5e98f',exact=a,frames=frames)
Path('verification.json').write_text(json.dumps(v,indent=2)+'\n')

