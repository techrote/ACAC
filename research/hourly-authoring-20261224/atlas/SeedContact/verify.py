"""Verify matched Workbench seed replays and emit sanitized atlas evidence."""
from pathlib import Path
from collections import Counter
import hashlib, json, struct, sys

root = Path(sys.argv[1])
head = json.loads((root/'receipts.json').read_text())
visual = json.loads((root/'Render/visual-run-receipts.json').read_text())
inputs = json.loads((root/'suite.json').read_text())
ticks = [0, 8, 16, 40, 96]
assert len(head) == len(visual) == len(inputs) == 4
out = []
for a, b, i in zip(head, visual, inputs):
    assert a['label'] == b['label'] == i['label']
    assert a['input_sha256'] == b['input_sha256'] == i['sha256']
    raw = (root/i['file']).read_bytes()
    assert len(raw) == 512*512*2 and hashlib.sha256(raw).hexdigest() == i['sha256']
    assert Counter(v for v, in struct.iter_unpack('<H', raw))[i['material']] == i['reference_count']
    assert a['initial_full_material_sha256'] == a['reset_full_material_sha256'] == b['initial_full_material_sha256'] == b['reset_full_material_sha256']
    assert a['reads'] == b['reads']
    assert a['reset'] == b['reset'] == a['reads'][0]
    assert [r['tick'] for r in a['reads']] == ticks
    assert all(r['water_cells'] == 0 for r in a['reads'])
    frames = []
    for t in ticks:
        pic = (root/'Render'/f"{a['label']}-t{t:02d}.png").read_bytes()
        assert len(pic) > 10000 and pic[:8] == bytes.fromhex('89504e470d0a1a0a')
        assert struct.unpack('>II', pic[16:24]) == (1440, 900)
        frames.append(hashlib.sha256(pic).hexdigest())
    out.append(dict(case=a['label'], source_plane_sha256=i['sha256'],
                    whole_reset_sha256=a['reset_full_material_sha256'],
                    samples=[dict(tick=r['tick'], seed=r['hist'].get('19',0), plant=r['hist'].get('11',0),
                                  materials=r['hist'], crop_sha256=r['crop_sha256']) for r in a['reads']],
                    frame_sha256=frames))
by_case = {r['case']:r['samples'] for r in out}
assert by_case['SeedContact'][0]['seed'] == 4 and by_case['SeedContact'][-1]['seed'] == 0
assert by_case['SeedContact'][0]['plant'] == 0 and by_case['SeedContact'][-1]['plant'] > 0
assert all(t['seed'] == 4 and t['plant'] == 0 for t in by_case['SeedBarrier'])
assert all(t['seed'] == t['plant'] == 0 for t in by_case['NoSeed'])
assert by_case['PlantReference'][0]['plant'] == 4
print(json.dumps(dict(size=[512,512], capture=[1440,900], ticks=ticks,
                      crop=[16,16,136,96], exact_graphical_headless_crop=True,
                      exact_material_reset=True, cases=out), indent=2))
