"""Seal rendered-vs-headless Workbench evidence without publishing images."""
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
                           far_roof=r['output_stock'],capture_sha256=sha(png),crop_sha256=r['crop_sha256']))
    assert report[3]['far_fire']==[44,0,0,0]
    assert all(entry['far_fire'][1:]==[0,0,0] for entry in report)
    assert report[-2]['fire'][2:]==[0,0] and report[-1]['fire'][2:]==[0,0]
    assert all(entry['roof']==[1450,1354,1450,1450] and entry['far_roof']==[312]*4 for entry in report)
    assert report[-1]['oil']==[20,14,219,432]
    boards.append(dict(label=spec['label'],material=spec['material'],plane_sha256=sha(raw),
                       whole_plane_reset_sha256=full,reads=report))
print(json.dumps(dict(engine='Workbench 047a8d743f8f',renderer='GTX 1650 SUPER Compatibility',
                      extent=[512,512],crop=[10,178,490,154],same_native_and_graphical_crops=True,
                      ordered_bays=['open lit','partitioned lit','water at starter','open unlit'],
                      boards=boards),indent=2))
