"""Verify reproducible native Fire Chase observations, not a flammability ranking."""
import hashlib,json
from pathlib import Path
root=Path(__file__).resolve().parent
read=lambda p:json.loads(p.read_text('utf-8-sig'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
spec=read(root/'suite.json')
head=read(root/'receipts.json')
graph=read(root/'Render/visual-run-receipts.json')
assert len(spec)==len(head)==len(graph)==2
cases=[]
for s,h,g in zip(spec,head,graph):
 assert s['label']==h['label']==g['label']
 assert s['sha256']==h['input_sha256']==g['input_sha256']==sha(root/s['file'])
 assert h['initial_full_material_sha256']==h['reset_full_material_sha256']==g['initial_full_material_sha256']==g['reset_full_material_sha256']
 assert h['reads']==g['reads'] and h['reset']==g['reset'] and h['reads'][0]==h['reset']
 rows=[{k:r[k] for k in ('tick','upper_fire','upper_smoke','upper_oil','upper_stock')} for r in h['reads']]
 assert [r['tick'] for r in rows]==[0,32,80,144,256]
 assert rows[0]['upper_stock']==[752]*4 and rows[0]['upper_oil']==[156]*4
 assert rows[0]['upper_fire']==[0]*4
 assert all(r['upper_fire'][2:]==[0,0] for r in rows)
 assert max(r['upper_fire'][0] for r in rows)>0
 frames=[dict(name=f.name,sha256=sha(f)) for f in sorted((root/'Render').glob(h['label']+'-t*.png'))]
 assert len(frames)==4
 cases.append(dict(label=s['label'],stock=s['material'],plane_sha256=s['sha256'],exact_reset_sha256=h['reset_full_material_sha256'],native_matches_render=True,samples=rows,private_frame_hashes=frames))
out=dict(title='Fire Chase',bays=['aligned opening','offset opening','sealed','aligned unlit'],render='Godot 4.7 Compatibility, GTX 1650 SUPER',cases=cases)
(root/'verification.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(cases))
