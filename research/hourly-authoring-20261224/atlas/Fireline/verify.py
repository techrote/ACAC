from pathlib import Path
import hashlib,json,struct,sys
root=Path(sys.argv[1])
def read(n):return json.loads((root/n).read_text('utf-8-sig'))
def sha(data):return hashlib.sha256(data).hexdigest()
spec,=read('suite.json')
a,=read('receipts.json')
b,=read('Render/visual-run-receipts.json')
assert spec['label']==a['label']==b['label']=='OilRacewayGrid'
raw=(root/spec['file']).read_bytes()
assert len(raw)==512*512*2 and sha(raw)==spec['sha256']==a['input_sha256']==b['input_sha256']
full=sha(b''.join(struct.pack('<I',v[0]) for v in struct.iter_unpack('<H',raw)))
for r in (a,b): assert r['initial_full_material_sha256']==r['reset_full_material_sha256']==full
rows=a['reads']
assert rows==b['reads'] and a['reset']==b['reset']==rows[0]
ticks=[0,8,32,96,192]
assert [r['tick'] for r in rows]==ticks
assert rows[0]['count']==spec['reference_count'] and rows[0]['water_cells']==spec['count_water']
assert all(x in (root/'Render/native-render.log').read_text('utf-8-sig') for x in ['GTX 1650 SUPER','Compatibility'])
report=[]
for r in rows:
    counts={k:[b.get(str(mid),0) for b in r['panels']]
            for k,mid in [('fire',6),('smoke',4),('oil',16),('water',3),('wicker',92)]}
    png=(root/'Render'/f"OilRacewayGrid-t{r['tick']:02d}.png").read_bytes()
    assert png[:8]==bytes.fromhex('89504e470d0a1a0a') and struct.unpack('>II',png[16:24])==(1440,900)
    report.append(dict(tick=r['tick'],**counts,downstream_fire=r['downstream_embers'],
        downstream_wood=r['output_stock'],capture_sha256=sha(png),crop_sha256=r['crop_sha256']))
assert report[-1]['downstream_fire']==[43,0,58,0]
assert report[-1]['wicker']==[378,306,378,378] and report[-1]['downstream_wood']==[810]*4
assert report[-1]['oil']==[42,232,197,621]
print(json.dumps(dict(engine='Workbench 047a8d743f8f',renderer='GTX 1650 SUPER Compatibility',
    extent=[512,512],crop=[10,178,490,154],same_native_and_graphical_crops=True,whole_plane_reset_sha256=full,
    plane_sha256=sha(raw),ordered_bays=['open lit','divided lit','wet lit','no starter'],reads=report),indent=2))
