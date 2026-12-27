"""Verify the exact native shutter operation and replay; export sanitized data."""
from pathlib import Path
from struct import iter_unpack,pack,unpack
import hashlib,json,sys
root=Path(sys.argv[1] if len(sys.argv)>1 else ".")
def read(file): return json.loads((root/file).read_text('utf-8-sig'))
def sha(data): return hashlib.sha256(data).hexdigest()
log=(root/'Render/native-render.log').read_text('utf-8-sig')
assert all(t in log for t in ['GTX 1650 SUPER','Compatibility'])
assert 'SCRIPT ERROR' not in log
boards=[]
def capture(label,tick):
 png=(root/'Render'/f'{label}-t{tick:02d}.png').read_bytes()
 assert png[:8]==bytes.fromhex('89504e470d0a1a0a') and unpack('>II',png[16:24])==(1440,900)
 return sha(png)
for spec,a,b in zip(read('suite.json'),read('receipts.json'),read('Render/visual-run-receipts.json'),strict=True):
 assert spec['label']==a['label']==b['label']
 raw=(root/spec['file']).read_bytes()
 assert len(raw)==512*512*2 and sha(raw)==spec['sha256']==a['input_sha256']==b['input_sha256']
 full=sha(b''.join(pack('<I',v[0]) for v in iter_unpack('<H',raw)))
 assert all(x['initial_full_material_sha256']==x['reset_full_material_sha256']==full for x in (a,b))
 rows=a['reads']
 assert rows==b['reads'] and a['reset']==b['reset']==rows[0]
 assert [r['tick'] for r in rows]==[0,16,48,96,144,256,384]
 assert rows[0]['count']==5800 and rows[0]['water_cells']==7800
 assert rows[0]['shutter_cells']==54 and all(r['shutter_cells']==0 for r in rows[1:])
 report=[]
 for r in rows:
  counts={k:[p.get(str(mid),0) for p in r['panels']] for k,mid in [('fire',6),('smoke',4),('oil',16),('water',3),('steam',22),('roof',spec['material'])]}
  report.append(dict(tick=r['tick'],**counts,far_fire=r['downstream_embers'],far_roof=r['output_stock'],
                     above_water=r['above_water'],starter_water=r['starter_water'],shutter_cells=r['shutter_cells'],
                     capture_sha256=capture(spec['label'],r['tick']),crop_sha256=r['crop_sha256']))
 assert report[0]['water']==[0,2600,2600,2600] and report[0]['fire']==[510]*4 and report[0]['roof']==[1450]*4
 assert report[0]['above_water']==[0,0,2600,2600]
 assert report[2]['starter_water'][3]>report[2]['starter_water'][2]>0
 assert report[2]['above_water'][3]<report[2]['above_water'][2]
 assert report[2]['fire'][3]<report[2]['fire'][2]
 assert report[-1]['fire'][3]==0 and report[-1]['fire'][2]>0
 boards.append(dict(label=spec['label'],material=spec['material'],plane_sha256=sha(raw),
                    whole_plane_reset_sha256=full,opened_capture_sha256=capture(spec['label']+'-open',0),reads=report))
assert len(boards)==2
print(json.dumps(dict(engine='Workbench 047a8d743f8f',renderer='GTX 1650 SUPER Compatibility',
 extent=[512,512],crop=[10,178,490,154],same_native_and_graphical_crops=True,opened_shutter_cells=54,
 ordered_bays=['dry','2600 floor prefill','2600 narrow header','2600 quick release'],boards=boards),indent=2))
