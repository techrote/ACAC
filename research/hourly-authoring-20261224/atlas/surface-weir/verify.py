"""Seal an isolated exact-pinned Workbench comparison; never publishes raw saves."""
from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().parent
load=lambda f:json.loads((p/f).read_text('utf-8-sig'))
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
[c], [h], [v] = load('suite.json'), load('receipts.json'), load('Render/visual-run-receipts.json')
assert c['label']==h['label']==v['label']=='SurfaceWeir'
assert c['sha256']==h['input_sha256']==v['input_sha256']==sha(p/c['file'])
assert h['reads']==v['reads'] and h['reset']==v['reset']==h['reads'][0]
assert h['initial_full_material_sha256']==h['reset_full_material_sha256']==v['initial_full_material_sha256']==v['reset_full_material_sha256']
assert [i['tick'] for i in h['reads']]==[0,32,80,144,256]
assert h['reads'][0]['oil']==[360]*4
assert h['reads'][0]['landing_oil']==[0]*4
assert all(row['fire']==[0]*4 for row in h['reads'])
assert all(row['oil']==[360]*4 for row in h['reads'])
assert [row['landing_oil'] for row in h['reads']]==[[0,0,0,0],[0,0,0,0],[0,24,0,0],[0,80,0,0],[0,125,0,0]]
frames=sorted((p/'Render').glob('SurfaceWeir-t*.png'))
assert len(frames)==4
out=dict(title='Surface Weir',build='047a8d743f8f362712f8b4ebbdf8de6c606a5ba2',renderer='Godot 4.7 Compatibility / DevRig',bays=['low crest/dry','low crest/wet','high crest/dry','high crest/wet'],start_sha256=c['sha256'],exact_reset_material_sha256=h['reset_full_material_sha256'],native_render_parity=True,readbacks=[{k:i[k] for k in ('tick','oil','landing_oil','lower_water')} for i in h['reads']],frames={f.name:sha(f) for f in frames})
(p/'verification.json').write_text(json.dumps(out,indent=2)+'\n')
for i in out['readbacks']:print(i)
