from pathlib import Path
from hashlib import sha256
import json
p=Path(__file__).resolve().parent
def read(f): return json.loads(f.read_text(encoding="utf-8"))
def digest(f): return sha256(f.read_bytes()).hexdigest()
head,=read(p/'receipts.json')
render,=read(p/'Render/visual-run-receipts.json')
keys=('input_sha256','initial_full_material_sha256','reset_full_material_sha256','reads','releases','reset')
for k in keys: assert head[k]==render[k], k
assert head['input_sha256']==digest(p/'CoralFeedRelay.u16')
assert head['initial_full_material_sha256']==head['reset_full_material_sha256']
rows={r['tick']:r for r in head['reads']}
assert list(rows)==[0,64,128,160,208,288,416]
assert all(r['water_cells']==0 and sum(r['growth'])==r['count'] for r in rows.values())
assert rows[0]['growth']==[1,1,1,1]
assert rows[0]['vein']==[49,46,49,45]
assert rows[208]['growth'][:3]==rows[128]['growth'][:3], "early long-line or control counts changed"
assert head['reset']['crop_sha256']==rows[0]['crop_sha256']
one,=head['releases']
assert one['tick']==128 and one['edit_cells']==3
assert one['before']['feed']==[0,0,0,0] and one['after']['feed']==[1,1,0,1]
for k in ('growth','vein','waste','water_cells','tick'): assert one['before'][k]==one['after'][k], k
base,last=rows[128],rows[416]
delta=[b-a for a,b in zip(base['growth'],last['growth'])]
assert delta[0]>0 and delta[1]==0 and delta[2]==0 and delta[3]>0, delta
assert last['feed']==[0,0,0,0] and last['waste']==[1,1,0,1]
frames=sorted((p/'Render').glob('CoralFeedRelay-t*.png'))
assert len(frames)==4 and all(f.stat().st_size>10000 for f in frames)
proof={k:head[k] for k in keys}
proof.update(pinned_app='047a8d743f8f362712f8b4ebbdf8de6c606a5ba2',renderer='Godot 4.7 Classic / GTX 1650 SUPER',frames={f.name:digest(f) for f in frames},growth_after_feed=delta,claim='Occupied Lumen Coral cells. Feed appears as NanoWaste in the inlet. No exact in-transit resource, photon, or biomass measurement.')
(p/'verification.json').write_text(json.dumps(proof,indent=2)+'\n',encoding='utf-8')
print('Exact headless/Classic parity and full reset; coral growth after staged feed:',delta)
