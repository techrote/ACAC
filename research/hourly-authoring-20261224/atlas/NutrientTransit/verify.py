"""Validate four matched CyberSand nutrient transport controls and disclose failures."""
from pathlib import Path
import hashlib,json,struct,sys

root=Path(sys.argv[1])
use_render='--headless-only' not in sys.argv[2:]
ticks=[0,64,192,400,640]
read=lambda p:json.loads((root/p).read_text('utf-8-sig'))
sha=lambda b:hashlib.sha256(b).hexdigest()
spec,head=read('suite.json'),read('receipts.json')
render=read('Render/visual-run-receipts.json') if use_render else head
if use_render:
    log=(root/'Render/native-render.log').read_text('utf-8-sig')
    assert 'GTX 1650 SUPER' in log and ('Compatibility' in log or 'OpenGL' in log)
assert [x['label'] for x in spec]==['FedIntact','FedGap','NoFeed','NoTip']
cases={}
for c,h,g in zip(spec,head,render,strict=True):
    label=c['label']
    raw=(root/c['file']).read_bytes()
    assert len(raw)==512*512*2 and sha(raw)==c['sha256']==h['input_sha256']==g['input_sha256']
    plane=sha(b''.join(struct.pack('<I',n[0]) for n in struct.iter_unpack('<H',raw)))
    assert all(r[k]==plane for r in (h,g) for k in ('initial_full_material_sha256','reset_full_material_sha256'))
    rows=h['reads']
    assert h['label']==g['label']==label and rows==g['reads'] and h['reset']==g['reset']==rows[0]
    assert [r['tick'] for r in rows]==ticks
    assert all(r['count']==c['reference_count'] for r in rows)
    assert all(r['hist'].get('1',0)==1752 for r in rows)
    assert all(r['hist'].get('166',0)==(32 if label=='FedGap' else 33) for r in rows)
    frames=[]
    if use_render:
        for t in ticks:
            image=(root/'Render'/f'{label}-t{t:02d}.png').read_bytes()
            assert image[:8]==bytes.fromhex('89504e470d0a1a0a') and struct.unpack('>II',image[16:24])==(1440,900)
            frames.append(sha(image))
    cases[label]=dict(start_sha256=sha(raw),reset_material_sha256=plane,
        scar_cells=[r['hist'].get('145',0) for r in rows],
        tip_x=[r['xsum'] if r['count'] else None for r in rows],
        nano_feed=[r['hist'].get('139',0) for r in rows],
        nano_waste=[r['hist'].get('140',0) for r in rows],
        material_crop_sha256=[r['crop_sha256'] for r in rows],frame_sha256=frames)
assert cases['NoTip']['scar_cells']==[0]*len(ticks)
assert cases['NoFeed']['nano_waste']==[0]*len(ticks)
assert cases['FedIntact']['nano_waste']==cases['FedGap']['nano_waste']==[0,1,1,1,1]
print(json.dumps(dict(extent=[512,512],crop=[16,16,215,96],ticks=ticks,fixture_adapter='Workbench 047a8d743f8f',
    renderer='DevRig GTX 1650 SUPER Compatibility' if use_render else None, native_captures=len(spec)*len(ticks) if use_render else 0,
    exact_graphical_headless_crop=use_render,exact_material_reset=True,cases=cases),indent=2))
