
"""Verify an isolated paired graphical/headless CyberSand Workbench run."""
from array import array
from pathlib import Path
import hashlib,json,struct,sys

root=Path(sys.argv[1]); ticks=[0,16,64,144,320]
loads=lambda f:json.loads((root/f).read_text('utf-8-sig'))
sha=lambda b:hashlib.sha256(b).hexdigest()
head,visual,starts=loads('receipts.json'),loads('Render/visual-run-receipts.json'),loads('suite.json')
assert [(c['label'],c['substrate']) for c in starts]==[('WallTip',1),('GlassTip',35),('FreeTip',0),('WallNoTip',1)]
assert 'GTX 1650 SUPER' in (root/'Render/native-render.log').read_text('utf-8-sig')
cases={}
for a,b,c in zip(head,visual,starts,strict=True):
    label=c['label']
    raw=(root/c['file']).read_bytes()
    assert len(raw)==512*512*2 and sha(raw)==c['sha256']==a['input_sha256']==b['input_sha256']
    source32=sha(b''.join(struct.pack('<I',i[0]) for i in struct.iter_unpack('<H',raw)))
    assert all(r[k]==source32 for r in (a,b) for k in ('initial_full_material_sha256','reset_full_material_sha256'))
    rows=a['reads']
    assert a['label']==b['label']==label and rows==b['reads'] and a['reset']==b['reset']==rows[0]
    assert [r['tick'] for r in rows]==ticks
    assert all(r['count']==c['reference_count'] for r in rows)
    if c['substrate']:
        assert all(r['hist'].get(str(c['substrate']),0)==288 for r in rows)
    frames=[]
    for t in ticks:
        raw_image=(root/'Render'/f'{label}-t{t:02d}.png').read_bytes()
        assert raw_image[:8]==bytes.fromhex('89504e470d0a1a0a') and struct.unpack('>II',raw_image[16:24])==(1440,900)
        assert len(raw_image)>10000
        frames.append(sha(raw_image))
    scars=[r['hist'].get('145',0) for r in rows]
    if label in ('FreeTip','WallNoTip'):
        assert scars==[0]*5 and all(r['crop_sha256']==rows[0]['crop_sha256'] for r in rows)
    else:
        assert scars[0]==0 and scars[-1]>=64 and scars==sorted(scars)
        assert all(n>0 for n in rows[-1]['outline_faces'])
    cases[label]=dict(start_sha256=sha(raw),reset_material_sha256=source32,substrate=c['substrate'],
        scar_cells=scars, tip_cells=[r['count'] for r in rows], scars_by_face=[r['outline_faces'] for r in rows],
        material_crop_sha256=[r['crop_sha256'] for r in rows],frame_sha256=frames)
print(json.dumps(dict(ticks=ticks, extent=[512,512],crop=[16,16,136,96],
    face_order=['top','right','bottom','left'],native_captures=20,
    renderer='DevRig GTX 1650 SUPER Compatibility',fixture_adapter='pinned Workbench 047a8d743f8f',
    exact_graphical_headless_crop=True,exact_material_reset=True,cases=cases),indent=2))
