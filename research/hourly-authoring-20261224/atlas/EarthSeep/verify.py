"""Verify exact Workbench reset, crop parity and the positive drain witness."""
from pathlib import Path
import hashlib,json,struct,sys
root=Path(sys.argv[1])
read=lambda p:json.loads((root/p).read_text('utf-8-sig'))
sha=lambda b:hashlib.sha256(b).hexdigest()
spec,head,render=read('suite.json'),read('receipts.json'),read('Render/visual-run-receipts.json')
log=(root/'Render/native-render.log').read_text('utf-8-sig')
assert 'GTX 1650 SUPER' in log and ('Compatibility' in log or 'OpenGL' in log)
ticks=[0,8,32,96]
cases={}
assert [c['label'] for c in spec]==['PackedEarth','RammedEarth','AdobeBrick','ClosedWall','OpenSlit']
for c,h,g in zip(spec,head,render,strict=True):
    label=c['label']
    raw=(root/c['file']).read_bytes()
    assert len(raw)==512*512*2 and sha(raw)==c['sha256']==h['input_sha256']==g['input_sha256']
    plane=sha(b''.join(struct.pack('<I',n[0]) for n in struct.iter_unpack('<H',raw)))
    assert all(r[k]==plane for r in (h,g) for k in ('initial_full_material_sha256','reset_full_material_sha256'))
    rows=h['reads']
    assert h['label']==g['label']==label and rows==g['reads'] and h['reset']==g['reset']==rows[0]
    assert [r['tick'] for r in rows]==ticks
    assert rows[0]['count']==c['reference_count'] and rows[0]['water_cells']==972
    frames=[]
    for t in ticks:
        image=(root/'Render'/f'{label}-t{t:02d}.png').read_bytes()
        assert image[:8]==bytes.fromhex('89504e470d0a1a0a') and struct.unpack('>II',image[16:24])==(1440,900)
        frames.append(sha(image))
    cases[label]=dict(material=c['material'],start_sha256=sha(raw),reset_material_sha256=plane,
        material_cells=[r['count'] for r in rows],occupied_water=[r['water_cells'] for r in rows],
        collector_water=[r['collected_water'] for r in rows],water_policy=rows[0]['water_policy'],wave_enabled=rows[0]['live_wave'],
        crop_sha256=[r['crop_sha256'] for r in rows],frame_sha256=frames)
    assert len({r['body_sha256'] for r in rows})==1
    assert all(r['collected_water']==0 for r in rows) if label!='OpenSlit' else rows[-1]['collected_water']>0
print(json.dumps(dict(extent=[512,512],crop=[16,16,215,96],collector=[40,64,120,48],ticks=ticks,fixture_adapter='Workbench 047a8d743f8f',
    renderer='DevRig GTX 1650 SUPER Compatibility',native_captures=len(spec)*len(ticks),
    exact_graphical_headless_crop=True,exact_material_reset=True,cases=cases),indent=2))
