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
assert [r['tick'] for r in reads]==[0,32,64,96,144,224,320]
assert [r['kelp'] for r in reads]==[[3,3,3,3],[4,3,3,3],[11,4,3,3],[24,4,3,3],[63,4,3,21],[149,54,3,81],[225,115,3,176]]
assert all(r['water'][2]==r['brine'][2]==0 and r['kelp'][2]==3 for r in reads)
one,=head['releases']
assert one['tick']==64 and one['edit_cells']==45
assert one['before']['caps']==[0,0,45,45] and one['after']['caps']==[0,0,45,0]
for k in ('water','brine','kelp','water_cells','tick'): assert one['before'][k]==one['after'][k], k
assert reads[2]['water'][3]==0 and reads[3]['water'][3]>1000 and reads[4]['kelp'][3]>3
assert reads[-1]['highest_kelp_y']==[201,217,268,214]
frames=sorted((p/'Render').glob('TideKelpNursery-t*.png'))
assert len(frames)==4 and all(f.stat().st_size>10000 for f in frames)
data={k:head[k] for k in keys}
data.update(pinned_app='047a8d743f8f362712f8b4ebbdf8de6c606a5ba2', renderer='Godot 4.7 Classic / GTX 1650 SUPER', frames={f.name:digest(f) for f in frames},claim='Occupied material cells, not biomass or liquid volume. No growth claim outside the staged fixture.')
(p/'verification.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
print('Exact headless/Classic parity, confined edit, verified reset and four Classic captures.')
