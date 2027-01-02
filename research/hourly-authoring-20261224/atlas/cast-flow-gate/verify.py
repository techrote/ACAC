from pathlib import Path
from hashlib import sha256
import json
p=Path(__file__).resolve().parent
def load(fn): return json.loads(fn.read_text())[0]
def digest(fn): return sha256(fn.read_bytes()).hexdigest()
head=load(p/'receipts.json')
render=load(p/'Render/visual-run-receipts.json')
for k in ('input_sha256','initial_full_material_sha256','reset_full_material_sha256','reads','releases','reset'):
 assert head[k]==render[k], k
assert head['initial_full_material_sha256']==head['reset_full_material_sha256']
before,a,b,c,d,e=head['reads']
assert b['glass']==[20,10,20,20] and b['molten']==[0]*4
assert b['lower']==[0]*4
assert c['lower']==[0,638,0,0] and d['lower']==[0,969,0,0]
assert e['lower'][0]==e['lower'][2]==0 and e['lower'][1]>0 and e['lower'][3]>0
assert e['glass']==[20,10,20,12]
data={k:head[k] for k in ('input_sha256','initial_full_material_sha256','reset_full_material_sha256','reads','releases')}
data.update(pinned_app='047a8d743f8f362712f8b4ebbdf8de6c606a5ba2',renderer='Godot 4.7 Classic / DevRig GTX 1650 SUPER',frames={f.name:digest(f) for f in sorted((p/'Render').glob('CastFlowGate-t*.png'))},claim='Counts are occupied material cells, not water volume or structural strength.')
assert len(data['frames'])==5
(p/'verification.json').write_text(json.dumps(data,indent=2)+'\n')
