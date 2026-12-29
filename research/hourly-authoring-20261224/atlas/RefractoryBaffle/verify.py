from pathlib import Path
import json
import re

def read(path):
    row, = json.loads(path.read_text(encoding='utf-8-sig'))
    row.pop('saved_path', None)
    assert row['initial_full_material_sha256'] == row['reset_full_material_sha256']
    assert re.fullmatch(r'[0-9a-f]{64}', row['input_sha256'])
    assert row['reset']['crop_sha256'] == row['reads'][0]['crop_sha256']
    return row

def reduce_row(row):
    return {k: row[k] for k in ('tick', 'oil', 'lower_lava', 'lower_fire', 'growth', 'feed', 'waste')}

if __name__ == '__main__':
    from sys import argv
    narrow_dir = Path(argv[1])
    wide_dir = Path(argv[2])
    narrow = read(narrow_dir / 'receipts.json')
    visual = read(narrow_dir / 'Render' / 'visual-run-receipts.json')
    assert narrow == visual, 'headless and rendered receipts disagree'
    assert all(k['oil'] == [720]*4 and k['lower_lava'] == [0]*4 and k['lower_fire'] == [0]*4 for k in narrow['reads'])
    assert max(k['growth'][0] for k in narrow['reads']) > 0
    assert max(k['growth'][1] for k in narrow['reads']) > 0
    wide = read(wide_dir / 'receipts.json')
    timeline = {k['tick']: k for k in wide['reads']}
    assert timeline[32]['lower_lava'][0] == 7 and timeline[32]['lower_fire'][0] == 0
    assert timeline[48]['lower_fire'][0] == 4
    assert timeline[208]['oil'][0] == 52 and timeline[416]['oil'] == [18, 720, 720, 30]
    assert timeline[8]['lower_fire'][3] > 0
    assert all(k['oil'][1:3] == [720,720] and k['lower_lava'][1:3] == [0,0] and k['lower_fire'][1:3] == [0,0] for k in wide['reads'])
    render_path = wide_dir / 'Render' / 'visual-run-receipts.json'
    if render_path.is_file():
        assert read(render_path) == wide, 'wide headless and rendered receipts disagree'
    wide_mode = 'headless and native Compatibility framebuffer' if render_path.is_file() else 'headless native Workbench'
    bundled = []
    for row, renderer in [(narrow,'headless and native Compatibility framebuffer'),(wide, wide_mode)]:
        bundled.append({**{k:row[k] for k in ('label','input_sha256','initial_full_material_sha256','reset_full_material_sha256')},
                        'verification': renderer, 'samples': [reduce_row(k) for k in row['reads']]})
    print(json.dumps(bundled, indent=2))

