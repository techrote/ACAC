"""Check native/headless equality and emit public-safe receipts."""
from pathlib import Path
from collections import Counter
import hashlib, json, struct, sys

root = Path(sys.argv[1])
head = json.loads((root/'receipts.json').read_text())
visual = json.loads((root/'Render/visual-run-receipts.json').read_text())
inputs = json.loads((root/'suite.json').read_text())
ticks = [0, 8, 16, 40, 96]
assert len(head) == len(visual) == len(inputs) == 3
out = []
for a, b, i in zip(head, visual, inputs):
    assert a['label'] == b['label'] == i['label']
    assert a['input_sha256'] == b['input_sha256'] == i['sha256']
    raw = (root/i['file']).read_bytes()
    assert len(raw) == 512*512*2 and hashlib.sha256(raw).hexdigest() == i['sha256']
    assert Counter(v for v, in struct.iter_unpack('<H', raw))[122] == i['reference_count']
    assert a['initial_full_material_sha256'] == a['reset_full_material_sha256'] == b['initial_full_material_sha256'] == b['reset_full_material_sha256']
    assert a['reads'] == b['reads'] and a['reset'] == b['reset'] == a['reads'][0]
    assert [r['tick'] for r in a['reads']] == ticks
    assert all(r['water_cells'] == 0 for r in a['reads'])
    frames = []
    for t in ticks:
        pic = (root/'Render'/f"{a['label']}-t{t:02d}.png").read_bytes()
        assert len(pic)>10000 and pic[:8]==bytes.fromhex('89504e470d0a1a0a')
        assert struct.unpack('>II',pic[16:24])==(1440,900)
        frames.append(hashlib.sha256(pic).hexdigest())
    out.append(dict(case=i['label'],source_plane_sha256=i['sha256'],
                    whole_reset_sha256=a['reset_full_material_sha256'],
                    samples=[dict(tick=r['tick'],quartz=r['hist'].get('122',0),
                                  solution=r['hist'].get('161',0),crop_sha256=r['crop_sha256']) for r in a['reads']],
                    frame_sha256=frames))
wet, control, dry = (r['samples'] for r in out)
assert wet[0]['quartz']==1 and wet[-1]['quartz']>1
assert all(r['quartz']+r['solution']==70*42 for r in wet)
assert all(r['quartz']==0 and r['solution']==70*42-1 for r in control)
assert all(r['quartz']==1 and r['solution']==0 for r in dry)
print(json.dumps(dict(size=[512,512],capture=[1440,900],ticks=ticks,crop=[16,16,136,96],
                      exact_graphical_headless_crop=True,exact_material_reset=True,cases=out),indent=2))
