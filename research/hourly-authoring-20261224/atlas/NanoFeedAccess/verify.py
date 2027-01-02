"""Check exact authored/reset material plane and native/visible agreement."""
from pathlib import Path
import hashlib,json,struct,sys
root=Path(sys.argv[1])
read=lambda f: json.loads((root/f).read_text('utf-8-sig'))
sha=lambda b: hashlib.sha256(b).hexdigest()
spec,head,render=read('suite.json'),read('receipts.json'),read('Render/visual-run-receipts.json')
log=(root/'Render/native-render.log').read_text('utf-8-sig')
assert 'GTX 1650 SUPER' in log and ('Compatibility' in log or 'OpenGL' in log)
ticks=[0,12,32,96]
assert [c['label'] for c in spec]==['SeedContact','SeedIsolated','SeedNoFeed','BranchContact','BranchNoFeed','FeedOnly']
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
    assert rows[0]['count']==c['reference_count']
    assert rows[0]['hist'].get('139',0)==(225 if c['feed']!='none' else 0)
    frames=[]
    for t in ticks:
        img=(root/'Render'/f'{label}-t{t:02d}.png').read_bytes()
        assert img[:8]==bytes.fromhex('89504e470d0a1a0a') and struct.unpack('>II',img[16:24])==(1440,900)
        frames.append(sha(img))
    cases[label]=dict(material=c['material'],feed=c['feed'],start_sha256=sha(raw),reset_material_sha256=plane,
      target_cells=[r['count'] for r in rows],hist=[r['hist'] for r in rows],bounds=[r['bounds'] for r in rows],
      crop_sha256=[r['crop_sha256'] for r in rows],frame_sha256=frames)
print(json.dumps(dict(extent=[512,512],crop=[16,16,215,96],ticks=ticks,fixture_adapter='Workbench 047a8d743f8f',
    renderer='DevRig GTX 1650 SUPER Compatibility',native_captures=len(spec)*len(ticks),
    exact_graphical_headless_crop=True,exact_material_reset=True,cases=cases),indent=2))
