"""Validate matched CyberSand Workbench runs; omit local paths and image bytes."""
from array import array
from pathlib import Path
import hashlib,json,struct,sys

root=Path(sys.argv[1]); ticks=[0,8,24,64]
read=lambda f:json.loads((root/f).read_text('utf-8-sig'))
sha=lambda b:hashlib.sha256(b).hexdigest()
head,render,inputs=read('receipts.json'),read('Render/visual-run-receipts.json'),read('suite.json')
assert [v['label'] for v in inputs]==['WaxCold','WaxLava','ShieldCold','ShieldLava','IceCold','IceLava']
assert 'GTX 1650 SUPER' in (root/'Render/native-render.log').read_text('utf-8-sig')
output={}
for a,b,c in zip(head,render,inputs,strict=True):
    label=c['label']; assert a['label']==b['label']==label
    raw=(root/c['file']).read_bytes()
    assert len(raw)==512*512*2 and sha(raw)==c['sha256']==a['input_sha256']==b['input_sha256']
    values=array('H');values.frombytes(raw)
    if sys.byteorder!='little':values.byteswap()
    plane=sha(b''.join(struct.pack('<I',i) for i in values))
    assert all(r[k]==plane for r in (a,b) for k in ('initial_full_material_sha256','reset_full_material_sha256'))
    rows=a['reads']
    assert rows==b['reads'] and a['reset']==b['reset']==rows[0]
    assert [r['tick'] for r in rows]==ticks
    assert rows[0]['count']==312 and rows[0]['hist'].get('8',0)==(182 if label.endswith('Lava') else 0)
    frames=[]
    for t in ticks:
        img=(root/'Render'/f'{label}-t{t:02d}.png').read_bytes()
        assert img[:8]==bytes.fromhex('89504e470d0a1a0a') and struct.unpack('>II',img[16:24])==(1440,900)
        assert len(img)>10000
        frames.append(sha(img))
    output[label]=dict(source_plane_sha256=sha(raw),whole_reset_sha256=plane,frame_sha256=frames,
        material=c['material'],counts=[r['count'] for r in rows],
        same_footprint=[r['body_sha256']==rows[0]['body_sha256'] for r in rows],
        histograms=[r['hist'] for r in rows],sample_sha256=[r['crop_sha256'] for r in rows])
for label in ('WaxCold','ShieldCold','ShieldLava','IceCold'):
    assert all(output[label]['same_footprint']) and output[label]['counts']==[312]*4
assert output['WaxLava']['counts']==[312,257,134,0]
assert [h.get('16',0) for h in output['WaxLava']['histograms']]==[0,55,178,312]
assert output['IceLava']['counts']==[312,207,72,81]
assert [h.get('13',0) for h in output['IceLava']['histograms']]==[0,100,181,182]
print(json.dumps(dict(ticks=ticks,extent=[512,512],crop=[16,16,136,96],native_captures=24,
    renderer="DevRig GTX 1650 SUPER Compatibility", exact_graphical_headless_crop=True,
    exact_material_reset=True,cases=output),indent=2))
