from pathlib import Path
from hashlib import sha256
import json
p=Path(__file__).resolve().parent
def load(fn): return json.loads(fn.read_text(encoding="utf-8"))[0]
def digest(fn): return sha256(fn.read_bytes()).hexdigest()
head=load(p/'receipts.json')
render=load(p/'Render/visual-run-receipts.json')
keys=('input_sha256','initial_full_material_sha256','reset_full_material_sha256','reads','releases','reset')
for k in keys: assert head[k]==render[k], k
assert head['initial_full_material_sha256']==head['reset_full_material_sha256']
reads=head['reads']
assert [r['tick'] for r in reads]==[0,16,48,64,96,144,224,320]
assert [r['growth'] for r in reads]==[[3,3,3,3],[21,22,3,3],[57,56,3,3],[74,72,3,3],[112,108,3,36],[161,160,3,91],[258,246,3,179],[279,279,3,243]]
assert all(r['water_cells']==0 and r['growth'][2]==3 for r in reads)
one,=head['releases']
assert one['tick']==64 and one['edit_cells']==3
assert one['before']['steel']==[219,3,0,0] and one['after']['steel']==[219,3,0,3]
for k in ('growth','highest_y','above_rail','water_cells','tick'): assert one['before'][k]==one['after'][k], k
assert reads[-1]['highest_y']==[202,202,282,212] and reads[-1]['above_rail']==[30,30,0,0]
frames=sorted((p/'Render').glob('BloomClimberHandoff-t*.png'))
assert len(frames)==4 and all(f.stat().st_size>10000 for f in frames)
data={k:head[k] for k in keys}
data.update(pinned_app='047a8d743f8f362712f8b4ebbdf8de6c606a5ba2', renderer='Godot 4.7 Classic / GTX 1650 SUPER', frames={f.name:digest(f) for f in frames},claim='Occupied Bloom Climber cells; no actor traversal, rail containment, or future growth beyond the fixture is established.')
(p/'verification.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
print('Exact headless/Classic parity, 3-cell staged support edit, verified reset and four Classic captures.')
