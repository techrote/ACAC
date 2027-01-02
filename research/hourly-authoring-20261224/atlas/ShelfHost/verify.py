from pathlib import Path
import hashlib,json,struct,sys
root=Path(sys.argv[1])
def read(name): return json.loads((root/name).read_text('utf-8-sig'))
def sha(data): return hashlib.sha256(data).hexdigest()
assert all(word in (root/'Render/native-render.log').read_text('utf-8-sig') for word in ('GTX 1650 SUPER','Compatibility'))
ticks=[0,128,512,1536]
cases={}
for spec,a,b in zip(read('suite.json'),read('receipts.json'),read('Render/visual-run-receipts.json'),strict=True):
    label=spec['label']
    assert label==a['label']==b['label']
    raw=(root/spec['file']).read_bytes()
    assert len(raw)==512*512*2 and sha(raw)==spec['sha256']==a['input_sha256']==b['input_sha256']
    full=sha(b''.join(struct.pack('<I',v[0]) for v in struct.iter_unpack('<H',raw)))
    for receipt in (a,b):
        assert receipt['initial_full_material_sha256']==receipt['reset_full_material_sha256']==full
    rows=a['reads']
    assert rows==b['reads'] and a['reset']==b['reset']==rows[0]
    assert [r['tick'] for r in rows]==ticks and rows[0]['count']==spec['reference_count']
    assert all(r['water_cells']==0 for r in rows)
    frames=[(root/'Render'/f'{label}-t{t:02d}.png').read_bytes() for t in ticks]
    assert all(raw[:8]==bytes.fromhex('89504e470d0a1a0a') and struct.unpack('>II',raw[16:24])==(1440,900) for raw in frames)
    cases[label]=dict(fungus=[r['count'] for r in rows],wood=[r['hist'].get('7',0) for r in rows],
        nano_waste=[r['hist'].get('140',0) for r in rows],bounds=[r['bounds'] for r in rows],
        whole_plane_reset_sha256=full,crop_sha256=[r['crop_sha256'] for r in rows],frame_sha256=list(map(sha,frames)))
assert set(cases)=={'DeadwoodContact','WallContact','DeadwoodUnseeded'}
assert not any(cases['DeadwoodUnseeded']['fungus'])
assert cases['DeadwoodContact']['fungus']==[1,2334,2651,2651]
assert cases['WallContact']['fungus']==[1,64,64,64]
assert cases['DeadwoodContact']['wood']==[5120,3408,3335,3271]
assert cases['DeadwoodUnseeded']['wood']==[5120]*4
assert cases['DeadwoodContact']['bounds'][-1][1]==283
assert cases['WallContact']['bounds'][-1][1]==395
print(json.dumps(dict(extent=[512,512],crop=[206,270,123,170],ticks=ticks,
    fixture_adapter='Workbench 047a8d743f8f',renderer='GTX 1650 SUPER Compatibility',
    native_captures=12,exact_graphical_headless_crop=True,exact_material_reset=True,cases=cases),indent=2))
