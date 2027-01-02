"""Verify native/graphical readback and emit a sanitized evidence summary."""
from pathlib import Path
from array import array
import hashlib, json, struct, sys

root = Path(sys.argv[1])
digest = lambda data: hashlib.sha256(data).hexdigest()
head = json.loads((root/'receipts.json').read_text())
visual = json.loads((root/'Render/visual-run-receipts.json').read_text())
inputs = json.loads((root/'suite.json').read_text())
ticks = [0, 8, 24, 48, 96, 160]
assert len(head) == len(visual) == len(inputs) == 3
cases = []
for a,b,i in zip(head,visual,inputs):
    assert a['label'] == b['label'] == i['label']
    raw = (root/i['file']).read_bytes()
    assert len(raw) == 512*512*2 and digest(raw) == a['input_sha256'] == b['input_sha256'] == i['sha256']
    vals = array('H')
    vals.frombytes(raw)
    if sys.byteorder != 'little':
        vals.byteswap()
    whole = b''.join(struct.pack('<I', v) for v in vals)
    assert digest(whole) == a['initial_full_material_sha256'] == a['reset_full_material_sha256'] == b['initial_full_material_sha256'] == b['reset_full_material_sha256']
    assert a['reads'] == b['reads'] and a['reset'] == b['reset'] == a['reads'][0]
    assert [r['tick'] for r in a['reads']] == ticks
    assert all(r['water_cells'] == i['count_water'] and r['hist'].get('28') == 492 for r in a['reads'])
    frames = []
    for t in ticks:
        pic = (root/'Render'/f"{a['label']}-t{t:02d}.png").read_bytes()
        assert len(pic)>10000 and pic[:8]==bytes.fromhex('89504e470d0a1a0a')
        assert struct.unpack('>II',pic[16:24])==(1440,900)
        frames.append(digest(pic))
    samples = [dict(tick=r['tick'],foam=r['hist'].get('163',0),aerogel=r['hist'].get('137',0),
                    occupied_water=r['water_cells'],crop_sha256=r['crop_sha256']) for r in a['reads']]
    cases.append(dict(case=i['label'],source_plane_sha256=i['sha256'],whole_reset_sha256=digest(whole),
                      samples=samples,frame_sha256=frames))
for case,foam,gel in zip(cases,([3,22,8,8,0,0],[3,23,8,4,0,0],[0]*6),([0,0,120,120,128,128],[0,0,94,98,102,102],[0]*6)):
    assert [r['foam'] for r in case['samples']]==foam
    assert [r['aerogel'] for r in case['samples']]==gel
print(json.dumps(dict(size=[512,512],capture=[1440,900],ticks=ticks,crop=[16,16,136,96],
                      exact_graphical_headless_crop=True,exact_material_reset=True,cases=cases),indent=2))

