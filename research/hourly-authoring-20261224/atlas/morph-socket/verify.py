"""Seal matched native Morph Socket trials and the editable pin-swap receipt."""
from pathlib import Path
import hashlib,json
p=Path(__file__).resolve().parent
load=lambda f:json.loads((p/f).read_text('utf-8-sig'))
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
[c],[h],[v]=load('suite.json'),load('receipts.json'),load('Render/visual-run-receipts.json')
assert c['label']==h['label']==v['label']=='MorphSocket'
assert c['sha256']==h['input_sha256']==v['input_sha256']==sha(p/c['file'])
assert h['reads']==v['reads'] and h['reset']==v['reset']==h['reads'][0]
assert h['initial_full_material_sha256']==h['reset_full_material_sha256']==v['initial_full_material_sha256']==v['reset_full_material_sha256']
assert [r['tick'] for r in h['reads']]==[0,16,48,96,160,256]
assert h['releases']==v['releases']==[dict(tick=48,bay=4,pins_replaced=48,before=[0,0,48,48],after=[0,0,48,0],socket_steel=[48,48,0,48],branch_before_resume=[48,0,0,0])]
assert h['reads'][0]['fuel']==[48]*4 and h['reads'][0]['feed']==[48,0,48,48]
assert h['reads'][0]['branch']==h['reads'][0]['waste']==[0]*4
for i,r in enumerate(h['reads'][1:],1):
 branch=[48,0,0,48 if i>=3 else 0]
 assert r['branch']==r['waste']==branch
 assert r['fuel']==[48-v for v in branch]
 assert r['feed']==[0,0,48,0 if i>=3 else 48]
 assert r['inhibit']==[0,0,48,0 if i>=3 else 48]
 assert r['socket_steel']==[48,48,0,48 if i>=3 else 0]
frames=sorted((p/'Render').glob('MorphSocket-t*.png'));assert len(frames)==4
out=dict(title='Morph Socket',build='047a8d743f8f362712f8b4ebbdf8de6c606a5ba2',renderer='Godot 4.7 Compatibility / DevRig',
  bays=['fed, steel contact','gel without feed, steel contact','fed, adjacent inhibitor held','fed, adjacent inhibitor replaced with steel at t48'],
  start_sha256=c['sha256'],exact_reset_material_sha256=h['reset_full_material_sha256'],native_render_parity=True,edit=h['releases'][0],
  readbacks=[dict({k:r[k] for k in ('tick','feed','inhibit','branch','waste','socket_steel')},morph_gel=r['fuel']) for r in h['reads']],frames={f.name:sha(f) for f in frames})
(p/'verification.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out['readbacks'][-1],separators=(',',':')))
