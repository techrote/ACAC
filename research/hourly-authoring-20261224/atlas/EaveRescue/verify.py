import hashlib,json
from pathlib import Path
root=Path(__file__).resolve().parent
read=lambda p:json.loads(p.read_text('utf-8-sig'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
head=read(root/'receipts.json')
visual=read(root/'Render/visual-run-receipts.json')
spec=read(root/'suite.json')
assert len(head)==len(visual)==len(spec)==2
summ=[]
for h,v,m in zip(head,visual,spec):
 assert h['label']==v['label']==m['label']
 assert h['input_sha256']==v['input_sha256']==m['sha256']==sha(root/m['file'])
 assert h['initial_full_material_sha256']==h['reset_full_material_sha256']==v['initial_full_material_sha256']==v['reset_full_material_sha256']
 assert h['reads']==v['reads'] and h['reset']==v['reset'] and h['releases']==v['releases']
 assert [(r['bay'],r['tick']) for r in h['releases']]==[(0,0),(1,48),(2,144)]
 assert all(r['water_count_unchanged'] and r['before'][r['bay']]==54 and r['after'][r['bay']]==0 for r in h['releases'])
 assert h['reads'][0]['water_cells']==10400 and h['reads'][0]['shutter_cells']==[54]*4
 assert h['reads'][-1]['shutter_cells']==[0,0,0,54] and h['reset']['shutter_cells']==[54]*4
 assert h['reads'][0]['far_stock']==[312]*4
 rows=[dict(tick=r['tick'],fire=[p.get('6',0) for p in r['panels']],far_fire=r['far_fire'],starter_water=r['starter_water'],far_stock=r['far_stock'],shutters=r['shutter_cells'],water=[p.get('3',0) for p in r['panels']]) for r in h['reads']]
 frames=[dict(name=f.name,sha256=sha(f)) for f in sorted((root/'Render').glob(h['label']+'-t*.png'))]
 assert len(frames)==4
 summ.append(dict(label=m['label'],stock_id=m['material'],input_plane_sha256=m['sha256'],identical_native_and_rendered_reads=True,exact_reset_material_sha256=h['initial_full_material_sha256'],validated_releases=h['releases'],samples=rows,private_frame_hashes=frames))
out=dict(title='Eave Rescue',water_cells_per_bay=2600,release_ticks=[0,48,144,None],render='DevRig NVIDIA GTX 1650 SUPER · Godot 4.7 Compatibility · native Workbench',cases=summ)
(root/'verification.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps([{c['label']:c['samples']} for c in summ]))
