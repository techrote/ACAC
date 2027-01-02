"""Verify exact 512-square start/reset and native/render parity for all cases."""
from pathlib import Path
import hashlib,json,struct,sys
root=Path(sys.argv[1])
read=lambda name: json.loads((root/name).read_text('utf-8-sig'))
sha=lambda data: hashlib.sha256(data).hexdigest()
spec,head,gpu=read('suite.json'),read('receipts.json'),read('Render/visual-run-receipts.json')
log=(root/'Render/native-render.log').read_text('utf-8-sig')
assert 'GTX 1650 SUPER' in log and 'Compatibility' in log
ticks=[0,2,8,32,96]
assert [c['label'] for c in spec]==['SodiumDry','SodiumWet','SaltDry','SaltWet','WallDry','WallWet']
cases={}
for c,h,g in zip(spec,head,gpu,strict=True):
    label=c['label']
    raw=(root/c['file']).read_bytes()
    assert len(raw)==512*512*2 and sha(raw)==c['sha256']==h['input_sha256']==g['input_sha256']
    plane=sha(b''.join(struct.pack('<I',x[0]) for x in struct.iter_unpack('<H',raw)))
    assert all(r[k]==plane for r in (h,g) for k in ('initial_full_material_sha256','reset_full_material_sha256'))
    rows=h['reads']
    assert h['label']==g['label']==label and rows==g['reads'] and h['reset']==g['reset']==rows[0]
    assert [r['tick'] for r in rows]==ticks and rows[0]['count']==c['reference_count'] and rows[0]['water_cells']==c['count_water']
    frames=[]
    for t in ticks:
        img=(root/'Render'/f'{label}-t{t:02d}.png').read_bytes()
        assert img[:8]==bytes.fromhex('89504e470d0a1a0a') and struct.unpack('>II',img[16:24])==(1440,900)
        frames.append(sha(img))
    cases[label]=dict(material=c['material'],wet=c['wet'],start_sha256=sha(raw),reset_material_sha256=plane,
      target_cells=[r['count'] for r in rows],hist=[r['hist'] for r in rows],bounds=[r['bounds'] for r in rows],
      crop_sha256=[r['crop_sha256'] for r in rows],frame_sha256=frames)
assert cases['SodiumDry']['target_cells']==[64]*5
assert cases['SodiumWet']['target_cells']==[64,56,35,0,0]
assert cases['SodiumWet']['hist'][3]['22']==87 and cases['SodiumWet']['hist'][3]['6']==41
assert cases['SaltWet']['target_cells']==[64,54,13,0,0]
assert [h.get('24',0) for h in cases['SaltWet']['hist']]==[0,20,102,128,128]
assert cases['WallWet']['target_cells']==[64]*5
for k in ('SodiumDry','SaltDry','SaltWet','WallDry','WallWet'):
    assert all(not any(h.get(m,0) for m in ('4','6','22')) for h in cases[k]['hist'])
print(json.dumps(dict(extent=[512,512],crop=[16,16,215,96],ticks=ticks,fixture_adapter='Workbench 047a8d743f8f',
    renderer='DevRig GTX 1650 SUPER Compatibility',native_captures=len(spec)*len(ticks),
    exact_graphical_headless_crop=True,exact_material_reset=True,cases=cases),indent=2))
