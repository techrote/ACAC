"""Seal one exact Workbench oil spill experiment; keep raw saves and captures local."""
from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().parent
load=lambda f:json.loads((p/f).read_text('utf-8-sig'))
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
[c],[h],[v]=load('suite.json'),load('receipts.json'),load('Render/visual-run-receipts.json')
assert c['label']==h['label']==v['label']=='DrainBeforeSpill'
assert c['sha256']==h['input_sha256']==v['input_sha256']==sha(p/c['file'])
assert h['reads']==v['reads'] and h['reset']==v['reset']==h['reads'][0]
assert h['initial_full_material_sha256']==h['reset_full_material_sha256']==v['initial_full_material_sha256']==v['reset_full_material_sha256']
assert h['releases']==v['releases']==[
 dict(tick=16,bay=3,before=[210]*4,opened=[210,210,0,210]),
 dict(tick=144,bay=4,before=[210,210,0,210],opened=[210,210,0,0])]
assert [i['tick'] for i in h['reads']]==[0,16,80,144,256,384]
assert all(row['oil']==[360]*4 and row['fire']==[0]*4 for row in h['reads'])
assert h['reads'][0]['lower_water']==[0,1664,1664,1664]
assert all(row['pit_oil'][:2]==row['pit_water'][:2]==[0,0] for row in h['reads'])
assert all(row['landing_oil'][0]==row['landing_oil'][2]==0 for row in h['reads'])
assert h['reads'][3]['landing_oil'][3]>30 and h['reads'][3]['pit_oil'][3]==0
final=h['reads'][-1]
assert final['landing_oil'][1]>100 and final['landing_oil'][3]>30
assert final['pit_oil'][2]>300 and 0<final['pit_oil'][3]<final['pit_oil'][2]
frames=sorted((p/'Render').glob('DrainBeforeSpill-t*.png'))
assert len(frames)==5
out=dict(title='Drain Before Spill',build='047a8d743f8f362712f8b4ebbdf8de6c606a5ba2',renderer='Godot 4.7 Compatibility / DevRig',bays=['dry intact','wet intact','wet drain t16','wet drain t144'],start_sha256=c['sha256'],exact_reset_material_sha256=h['reset_full_material_sha256'],native_render_parity=True,edits=h['releases'],readbacks=[{k:i[k] for k in ('tick','oil','landing_oil','pit_oil','pit_water')} for i in h['reads']],frames={f.name:sha(f) for f in frames})
(p/'verification.json').write_text(json.dumps(out,indent=2)+'\n')
for i in out['readbacks']:print(i)
