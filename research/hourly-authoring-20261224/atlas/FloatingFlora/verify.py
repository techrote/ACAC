"""Check authored/reset bytes and renderer/native agreement; emit no private paths."""
from pathlib import Path
import hashlib,json,struct,sys
root=Path(sys.argv[1])
read=lambda p:json.loads((root/p).read_text('utf-8-sig'))
sha=lambda b:hashlib.sha256(b).hexdigest()
spec,head,render=read('suite.json'),read('receipts.json'),read('Render/visual-run-receipts.json')
log=(root/'Render/native-render.log').read_text('utf-8-sig')
assert 'GTX 1650 SUPER' in log and ('Compatibility' in log or 'OpenGL' in log)
ticks=[0,48,128,256]
cases={}
assert [c['label'] for c in spec]==['FernDry','FernWet','LilyDry','LilyWet','NoPlantWet']
for c,h,g in zip(spec,head,render,strict=True):
    label=c['label']
    raw=(root/c['file']).read_bytes()
    assert len(raw)==512*512*2 and sha(raw)==c['sha256']==h['input_sha256']==g['input_sha256']
    plane=sha(b''.join(struct.pack('<I',n[0]) for n in struct.iter_unpack('<H',raw)))
    assert all(r[k]==plane for r in (h,g) for k in ('initial_full_material_sha256','reset_full_material_sha256'))
    rows=h['reads']
    assert h['label']==g['label']==label and rows==g['reads'] and h['reset']==g['reset']==rows[0]
    assert [r['tick'] for r in rows]==ticks
    assert rows[0]['count']==c['reference_count'] and rows[0]['water_cells']==c['count_water']
    frames=[]
    for t in ticks:
        image=(root/'Render'/f'{label}-t{t:02d}.png').read_bytes()
        assert image[:8]==bytes.fromhex('89504e470d0a1a0a') and struct.unpack('>II',image[16:24])==(1440,900)
        frames.append(sha(image))
    cases[label]=dict(material=c['material'],start_sha256=sha(raw),reset_material_sha256=plane,
        target_cells=[r['count'] for r in rows],occupied_water=[r['water_cells'] for r in rows],
        at_or_above_initial_surface=[r['at_or_above_surface'] for r in rows],
        inclusive_bounds=[r['bounds'] for r in rows],crop_sha256=[r['crop_sha256'] for r in rows],frame_sha256=frames)
assert cases['NoPlantWet']['target_cells']==[0]*4
assert all(not row['hist'].get(mid,0) for row in head[-1]['reads'] for mid in ('179','192'))
expected={
    'FernDry':[3,0,0,0], 'FernWet':[3,233,274,274],
    'LilyDry':[3,3,3,3], 'LilyWet':[3,229,252,252],
}
assert all(cases[label]['target_cells']==values for label,values in expected.items())
print(json.dumps(dict(extent=[512,512],crop=[16,16,215,96],ticks=ticks,fixture_adapter='Workbench 047a8d743f8f',
    renderer='DevRig GTX 1650 SUPER Compatibility',native_captures=len(spec)*len(ticks),
    exact_graphical_headless_crop=True,exact_material_reset=True,cases=cases),indent=2))
