from pathlib import Path
from hashlib import sha256
import json
d=Path(__file__).resolve().parent
a=json.loads((d/'receipts.json').read_text())[0]
b=json.loads((d/'Render/visual-run-receipts.json').read_text())[0]
assert a['reads']==b['reads']
assert a['initial_full_material_sha256']==a['reset_full_material_sha256']==b['initial_full_material_sha256']==b['reset_full_material_sha256']
assert a['reset']==a['reads'][0]==b['reset']
assert a['reads'][0]['pilot']==[1,1,1,1]
assert a['reads'][0]['gate_floor']==[20,20,20,20]
assert a['reads'][-1]['pilot']==[0,1,1,0]
assert a['reads'][-1]['gate_floor']==[0,20,20,20]
assert a['reads'][-1]['cullet_below_gate']==[20,0,0,0]
r={k:a[k] for k in ('label','input_sha256','initial_full_material_sha256','reset_full_material_sha256','reads')}
r['native_runtime_sha256']='2ec0125d1b861655e391c9e75f7edeebac981959dd9e56a5ebb9123f2e6d0447'
r['graphical_renderer']='Compatibility / GTX 1650 SUPER'
r['frame_sha256']={f.name:sha256(f.read_bytes()).hexdigest() for f in sorted((d/'Render').glob('*.png'))}
assert len(r['frame_sha256'])==3
(d/'verification.json').write_text(json.dumps(r,indent=2)+'\n')