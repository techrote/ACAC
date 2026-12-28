"""Seal exact native condensate controls; private native saves and captures stay out."""
from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().parent
load=lambda f:json.loads((p/f).read_text('utf-8-sig'))
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
[c],[h],[v]=load('suite.json'),load('receipts.json'),load('Render/visual-run-receipts.json')
assert c['label']==h['label']==v['label']=='CondensateLatch'
assert c['sha256']==h['input_sha256']==v['input_sha256']==sha(p/c['file'])
assert h['reads']==v['reads'] and h['reset']==v['reset']==h['reads'][0]
assert h['initial_full_material_sha256']==h['reset_full_material_sha256']==v['initial_full_material_sha256']==v['reset_full_material_sha256']
assert [r['tick'] for r in h['reads']]==[0,48,96,160,192,224,256,384]
t={r['tick']:r for r in h['reads']}
assert t[0]['gate']==[304]*4 and t[0]['steam']==[1596]*4
assert t[0]['fire']==[1152,1152,1152,0]
assert h['releases']==v['releases'] and len(h['releases'])==2
for e,tick,bay,before,after in zip(h['releases'],(48,192),(1,2),([304]*4,[0,304,304,304]),([0,304,304,304],[0,0,304,304])):
 assert e==dict(tick=tick,bay=bay,before=before,opened=after,water_below=t[tick]['lower_water'])
assert t[160]['steam'][0]>1200 and t[160]['lower_water']==[0]*4
assert t[192]['lower_water']==[0]*4 and t[192]['upper_water'][1]>500 and t[192]['steam'][1]==0
assert t[224]['lower_water'][0]>100 and t[224]['lower_water'][1]>100
assert all(r['lower_water'][2:]==[0,0] and r['gate'][2:]==[304,304] and r['fire'][3]==0 for r in h['reads'])
assert max(t[256]['fire'][:2]) < t[256]['fire'][2]
frames=sorted((p/'Render').glob('CondensateLatch-t*.png'));assert len(frames)==5
out=dict(title='Condensate Latch',build='047a8d743f8f362712f8b4ebbdf8de6c606a5ba2',renderer='Godot 4.7 Compatibility / DevRig',bays=['hot acrylic outlet opened t48','hot acrylic outlet opened t192','hot terracotta held sealed','cold acrylic held sealed'],start_sha256=c['sha256'],exact_reset_material_sha256=h['reset_full_material_sha256'],native_render_parity=True,edits=h['releases'],readbacks=[{k:i[k] for k in ('tick','gate','steam','upper_water','lower_water','fire','oil')} for i in h['reads']],frames={f.name:sha(f) for f in frames})
(p/'verification.json').write_text(json.dumps(out,indent=2)+'\n')
for i in out['readbacks']:print(i)
