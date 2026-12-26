"""Verify the material receipts and emit no paths or raw image data."""
from array import array
from pathlib import Path
import hashlib,json,struct,sys

root=Path(sys.argv[1])
read=lambda f:json.loads((root/f).read_text('utf-8-sig'))
sha=lambda b:hashlib.sha256(b).hexdigest()
head,render,inputs=read('receipts.json'),read('Render/visual-run-receipts.json'),read('suite.json')
ticks=[0,8,24,48,96,160,256]
oil_by_case=[[544,540,534,531,524,520,513],[544,540,534,532,528,528,528],[0]*7,[0]*7]
assert len(head)==len(render)==len(inputs)==4
assert 'GTX 1650 SUPER' in (root/'Render/native-render.log').read_text('utf-8-sig')
cases=[]
for a,b,c,want_oil in zip(head,render,inputs,oil_by_case,strict=True):
    label=c['label']
    assert a['label']==b['label']==label
    raw=(root/c['file']).read_bytes()
    assert len(raw)==512*512*2 and sha(raw)==c['sha256']==a['input_sha256']==b['input_sha256']
    values=array('H');values.frombytes(raw)
    if sys.byteorder!='little':values.byteswap()
    wide=sha(b''.join(struct.pack('<I',i) for i in values))
    assert wide==a['initial_full_material_sha256']==a['reset_full_material_sha256']==b['initial_full_material_sha256']==b['reset_full_material_sha256']
    rows=a['reads']
    assert rows==b['reads'] and a['reset']==b['reset']==rows[0]
    assert [r['tick'] for r in rows]==ticks
    assert [r['hist'].get('16',0) for r in rows]==want_oil
    assert all(r['count']==c['reference_count'] and r['hist'].get('28')==492 and set(r['hist'])<={'3','16','28','162'} for r in rows)
    assert all(r['water_cells']==c['count_water'] for r in rows)
    d=[]
    for t in ticks:
        pic=(root/'Render'/f'{label}-t{t:02d}.png').read_bytes()
        assert len(pic)>10000 and pic[:8]==bytes.fromhex('89504e470d0a1a0a') and struct.unpack('>II',pic[16:24])==(1440,900)
        d.append(sha(pic))
    cases.append(dict(case=label,source_plane_sha256=sha(raw),whole_reset_sha256=wide,frame_sha256=d,
        visible_oil=want_oil,occupied_water=c['count_water'],wick_cells=c['reference_count'],crop_sha256=[r['crop_sha256'] for r in rows]))
assert 544-oil_by_case[1][-1]==4*4 and 544-oil_by_case[0][-1]>4*4
print(json.dumps(dict(ticks=ticks,size=[512,512],crop=[16,16,136,96],renderer="DevRig GTX 1650 SUPER Compatibility",
    exact_graphical_headless_crop=True,exact_material_reset=True,
    isolated_lower_strip_capacity_cells=16,cases=cases),indent=2))
