"""Seal the exact native casting matrix, after visual review of the Classic frames."""
from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().parent
load=lambda f:json.loads((p/f).read_text('utf-8-sig'))
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
[c],[h],[v]=load('suite.json'),load('receipts.json'),load('Render/visual-run-receipts.json')
assert c['label']==h['label']==v['label']=='SplitCastingMold'
assert c['sha256']==h['input_sha256']==v['input_sha256']==sha(p/c['file'])
assert h['reads']==v['reads'] and h['reset']==v['reset']==h['reads'][0]
assert h['initial_full_material_sha256']==h['reset_full_material_sha256']==v['initial_full_material_sha256']==v['reset_full_material_sha256']
assert [r['tick'] for r in h['reads']]==[0,96,384,720,768,896,1024]
assert h['releases']==v['releases']==[dict(tick=96,bay=3,divider_cells=24,molten_before=[48,72,72,48],molten_after=[48,72,48,48],center_before=[24,0,0,24],center_after=[24,0,24,24],glass_now=[0,0,0,0])]
t={r['tick']:r for r in h['reads']}
for tick in t:
 r=t[tick]
 assert r['lava']==[0,0,0,24] and r['fuel'][1]==72
 assert r['pipe']==[2328,2304,2328 if tick>96 else 2304,2304]
 assert r['glass_left'][3]==0
 assert r['glass_right'][3]==(24 if tick>=720 else 0)
 assert r['glass']==[48 if tick>=720 else 0,0,48 if tick>=896 else 0,24 if tick>=720 else 0]
 assert [r['fuel'][i]+r['glass'][i] for i in range(4)]==[48,72,48 if tick>96 else 72,48]
frames=sorted((p/'Render').glob('SplitCastingMold-t*.png')); assert len(frames)==5
out=dict(title='Split Casting Mold',build='047a8d743f8f362712f8b4ebbdf8de6c606a5ba2',renderer='Godot 4.7 Compatibility / DevRig',
 bays=['pre-separated cold beads','continuous three-cell melt','continuous melt split by operator at t96','pre-separated beads with one neighboring Lava cell'],
 start_sha256=c['sha256'],exact_reset_material_sha256=h['reset_full_material_sha256'],native_render_parity=True,edit=h['releases'][0],
 readbacks=[dict({k:r[k] for k in ('tick','pipe','center','glass','glass_left','glass_right','lava')},molten_glass=r['fuel']) for r in h['reads']],
 frames={f.name:sha(f) for f in frames})
(p/'verification.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out['readbacks'][-1],separators=(',',':')))
