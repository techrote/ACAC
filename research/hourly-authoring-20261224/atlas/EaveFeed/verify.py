"""Verify staged eave-feed Workbench evidence without storing shots or raw planes in Git."""
from pathlib import Path
from struct import iter_unpack,pack,unpack
import hashlib,json,sys
root=Path(sys.argv[1] if len(sys.argv)>1 else ".")
def read(file): return json.loads((root/file).read_text('utf-8-sig'))
def sha(data): return hashlib.sha256(data).hexdigest()
assert all(token in (root/'Render/native-render.log').read_text('utf-8-sig')
           for token in ['GTX 1650 SUPER','Compatibility'])
boards=[]
for spec,a,b in zip(read('suite.json'),read('receipts.json'),read('Render/visual-run-receipts.json'),strict=True):
    assert spec['label']==a['label']==b['label']
    raw=(root/spec['file']).read_bytes()
    assert len(raw)==512*512*2 and sha(raw)==spec['sha256']==a['input_sha256']==b['input_sha256']
    full=sha(b''.join(pack('<I',v[0]) for v in iter_unpack('<H',raw)))
    for r in (a,b): assert r['initial_full_material_sha256']==r['reset_full_material_sha256']==full
    rows=a['reads']
    assert rows==b['reads'] and a['reset']==b['reset']==rows[0]
    assert [r['tick'] for r in rows]==[0,16,64,144,256,384]
    assert rows[0]['count']==spec['reference_count'] and rows[0]['water_cells']==spec['count_water']
    report=[]
    for r in rows:
        counts={k:[p.get(str(mid),0) for p in r['panels']]
                for k,mid in [('fire',6),('smoke',4),('oil',16),('water',3),('steam',22),('roof',spec['material'])]}
        png=(root/'Render'/f"{spec['label']}-t{r['tick']:02d}.png").read_bytes()
        assert png[:8]==bytes.fromhex('89504e470d0a1a0a') and unpack('>II',png[16:24])==(1440,900)
        report.append(dict(tick=r['tick'],**counts,far_fire=r['downstream_embers'],
                           far_roof=r['output_stock'],above_water=r['above_water'],
                           capture_sha256=sha(png),crop_sha256=r['crop_sha256']))
    assert report[0]['water']==[0,800,2600,2600]
    assert report[0]['above_water']==[0,0,0,2600]
    assert len(set(report[0]['fire']))==len(set(report[0]['roof']))==1
    assert max(r['far_fire'][0] for r in report)>0
    assert [r['far_fire'] for r in report]==[[0,0,0,0],[0,0,0,0],[39,36,1,43],[44,31,13,32],[12,21,0,0],[7,13,0,0]]
    assert [r['above_water'][3] for r in report]==[2600,2343,2118,1797,1318,829]
    assert report[-1]['fire']==[41,35,4,20]
    boards.append(dict(label=spec['label'],material=spec['material'],plane_sha256=sha(raw),
                       whole_plane_reset_sha256=full,reads=report))
print(json.dumps(dict(engine='Workbench 047a8d743f8f',renderer='GTX 1650 SUPER Compatibility',
                      extent=[512,512],crop=[10,178,490,154],same_native_and_graphical_crops=True,
                      ordered_bays=['open lit dry','800 below ignition','2600 floor prefill','2600 gravity feed'],
                      boards=boards),indent=2))
