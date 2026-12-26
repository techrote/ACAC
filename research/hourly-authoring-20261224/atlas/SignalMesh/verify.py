"""Verify native plane/reset parity and record existing signal captures."""
from pathlib import Path
from struct import unpack_from
import hashlib,json,sys
p=Path(sys.argv[1])
sha=lambda data:hashlib.sha256(data).hexdigest()
read=lambda name:json.loads((p/name).read_text(encoding='utf-8-sig'))
suite=read('suite.json')
log=(p/'Render/native-render.log').read_text(errors='replace')
assert 'Compatibility' in log and 'GTX 1650 SUPER' in log
evidence=[]
for c,h,g in zip(suite,read('receipts.json'),read('Render/visual-run-receipts.json'),strict=True):
    assert c['label']==h['label']==g['label']
    assert sha((p/c['file']).read_bytes())==c['sha256']==h['input_sha256']==g['input_sha256']
    assert h['initial_full_material_sha256']==h['reset_full_material_sha256']==g['initial_full_material_sha256']==g['reset_full_material_sha256']
    assert h['reads']==g['reads'] and h['reset']==g['reset']==h['reads'][0]
    frames=[]
    for t,row in zip([0,8,32,64,112],h['reads'],strict=True):
        assert row['tick']==t and row['count']==35 and row['water_cells']==0
        assert row['crop_sha256']==h['reads'][0]['crop_sha256']
        png=(p/'Render'/f"{c['label']}-t{t:02d}.png").read_bytes()
        assert png[:8]==b'\x89PNG\r\n\x1a\n'
        size=unpack_from('>II',png,16)
        assert size==(1440,900)
        frames.append(dict(tick=t,size=list(size),sha256=sha(png)))
    evidence.append(dict(label=c['label'],input_sha256=c['sha256'],mesh_cells=35,initial_full_material_sha256=h['initial_full_material_sha256'],reset_full_material_sha256=h['reset_full_material_sha256'],static_crop_sha256=h['reads'][0]['crop_sha256'],frames=frames))
assert len(evidence)==4
result=dict(source='047a8d743f8f362712f8b4ebbdf8de6c606a5ba2',renderer='Godot 4.7 OpenGL Compatibility / GTX 1650 SUPER',extent=[512,512],pocket=[16,16,136,96],cases=evidence)
print(json.dumps(result,indent=2))

