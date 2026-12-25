"""Check complete native/readback witnesses and emit shareable hashes and counts."""
from pathlib import Path
from collections import Counter
import hashlib, json, struct, sys

root = Path(sys.argv[1])
head = json.loads((root/'receipts.json').read_text())
visual = json.loads((root/'Render/visual-run-receipts.json').read_text())
inputs = json.loads((root/'suite.json').read_text())
ticks = [0, 8, 32, 96]
assert len(head) == len(visual) == len(inputs) == 8
out = []
for a, b, i in zip(head, visual, inputs):
    assert a['label'] == b['label'] == i['label']
    assert a['input_sha256'] == b['input_sha256'] == i['sha256']
    raw = (root/i['file']).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == i['sha256']
    assert Counter(v for v, in struct.iter_unpack('<H', raw))[i['material']] == i['reference_count'] == 288
    assert a['initial_full_material_sha256'] == a['reset_full_material_sha256'] == b['initial_full_material_sha256'] == b['reset_full_material_sha256']
    assert a['reads'] == b['reads']
    assert a['reset'] == b['reset'] == a['reads'][0]
    assert [r['tick'] for r in a['reads']] == ticks
    assert all(r['count'] == 288 and r['body_sha256'] == a['reads'][0]['body_sha256'] for r in a['reads'])
    assert a['reads'][0]['water_cells'] == i['count_water']
    frames = []
    for t in ticks:
        pic = (root/'Render'/f"{a['label']}-t{t:02d}.png").read_bytes()
        assert len(pic) > 10000 and pic[:8] == b'\x89PNG\r\n\x1a\n'
        assert struct.unpack('>II', pic[16:24]) == (1440, 900)
        frames.append(hashlib.sha256(pic).hexdigest())
    out.append(dict(case=a['label'], material=i['material'], source_plane_sha256=i['sha256'],
                    whole_reset_sha256=a['reset_full_material_sha256'],
                    specimen_mask_sha256=a['reads'][0]['body_sha256'],
                    samples=[dict(tick=r['tick'], specimen=r['count'], water=r['water_cells'],
                                  materials=r['hist'], crop_sha256=r['crop_sha256']) for r in a['reads']],
                    frame_sha256=frames))
print(json.dumps(dict(size=[512,512], capture=[1440,900], ticks=ticks,
                      crop=[16,16,136,96], exact_graphical_headless_crop=True,
                      exact_material_reset=True, cases=out), indent=2))
