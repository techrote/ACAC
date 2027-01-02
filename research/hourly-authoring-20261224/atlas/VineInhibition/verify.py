
"""Check exact reset and native/headless agreement for the vine contact fixtures."""
from pathlib import Path
import hashlib,json,struct,sys

root=Path(sys.argv[1])
graphical='--headless-only' not in sys.argv[2:]
ticks=[0,8,32,96]
read=lambda p:json.loads((root/p).read_text('utf-8-sig'))
sha=lambda b:hashlib.sha256(b).hexdigest()
spec,head=read('suite.json'),read('receipts.json')
render=read('Render/visual-run-receipts.json') if graphical else head
if graphical:
    log=(root/'Render/native-render.log').read_text('utf-8-sig')
    assert 'GTX 1650 SUPER' in log and ('Compatibility' in log or 'OpenGL' in log)
assert [x['label'] for x in spec]==['Open','WallContact','InhibitorContact','InhibitorOffset']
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
    assert rows[0]['count']==4 and all(r['water_cells']==0 for r in rows)
    assert all(r['hist'].get('148',0)==(4 if label.startswith('Inhibitor') else 0) for r in rows)
    frames=[]
    if graphical:
        for t in ticks:
            image=(root/'Render'/f'{label}-t{t:02d}.png').read_bytes()
            assert image[:8]==bytes.fromhex('89504e470d0a1a0a') and struct.unpack('>II',image[16:24])==(1440,900)
            frames.append(sha(image))
    cases[label]=dict(start_sha256=sha(raw),reset_material_sha256=plane,
        vine_cells=[r['count'] for r in rows],
        vine_mask_sha256=[r['body_sha256'] for r in rows],
        material_crop_sha256=[r['crop_sha256'] for r in rows],frame_sha256=frames)
assert cases['InhibitorContact']['vine_cells']==[4]*len(ticks)
assert len(set(cases['InhibitorContact']['vine_mask_sha256']))==1
assert all(cases[c]['vine_cells'][-1]>4 for c in ('Open','WallContact','InhibitorOffset'))
print(json.dumps(dict(extent=[512,512],crop=[16,16,215,96],ticks=ticks,fixture_adapter='Workbench 047a8d743f8f',
    renderer='DevRig GTX 1650 SUPER Compatibility' if graphical else None,native_captures=len(spec)*len(ticks) if graphical else 0,
    exact_graphical_headless_crop=graphical,exact_material_reset=True,cases=cases),indent=2))
