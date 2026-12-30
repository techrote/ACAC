from pathlib import Path
from hashlib import sha256
import json
d=Path(__file__).resolve().parent
def read(p): return json.loads(p.read_text(encoding='utf-8'))[0]
head,graphics=[read(p) for p in (d/'receipts.json',d/'Render/visual-run-receipts.json')]
keys=['label','input_sha256','initial_full_material_sha256','reset_full_material_sha256','reads','releases','reset']
assert {k:head[k] for k in keys}=={k:graphics[k] for k in keys}
assert sha256((d/'SwellClayThroat.play').read_bytes()).hexdigest()==head['input_sha256']
assert head['initial_full_material_sha256']==head['reset_full_material_sha256']
assert head['reset']==head['reads'][0]
reads={r['tick']:r for r in head['reads']}
assert set(reads)=={0,16,48,96,160,320,400,640,1000,1600}
assert reads[0]['clay']==[25]*3 and reads[0]['swollen']==[0]*3
assert reads[0]['opening_empty']==[97]*3 and reads[0]['water']==[8,0,8]
assert reads[16]['opening_swollen']==[10,0,0]
assert head['releases'][0]['tick']==320 and head['releases'][0]['erased_count']==9
for t,r in reads.items():
    assert r['oil']==[70]*3 and r['oil_received'][0]==0
    assert r['clay'][1:]==[25,25] and r['swollen'][1:]==[0,0]
    assert r['opening_water']==[0]*3
    assert r['opening_swollen']==[x.count(234) for x in r['opening']]
    assert r['opening_empty']==[x.count(0) for x in r['opening']]
    assert all(len(x)==97 for x in r['opening'])
    if t>=48:
        assert r['clay']==[0,25,25] and r['swollen']==[48,0,0]
        assert r['opening_swollen']==[23,0,0]
    if t<=320:
        assert r['oil_received']==[0]*3
assert reads[640]['oil_received']==[0,4,4]
assert reads[1000]['oil_received']==[0,16,14]
assert reads[1600]['oil_received']==[0,20,22]
frames={}
for t in (0,96,320,640,1600):
    b=(d/'Render'/f'SwellClayThroat-t{t:02d}.png').read_bytes()
    assert b[:8]==b"\x89PNG\r\n\x1a\n" and len(b)>1000
    frames[t]={'sha256':sha256(b).hexdigest(),'size_bytes':len(b),'dimensions':[int.from_bytes(b[o:o+4],'big') for o in (16,20)]}
for logpath in (d/'Head.out',d/'Render/native-render.log'):
    log=logpath.read_text(encoding='utf-8',errors='replace')
    assert 'LIVING_ATLAS_PASS' in log and 'LIVING_ATLAS_FAIL' not in log and 'SCRIPT ERROR' not in log
log=(d/'Render/native-render.log').read_text(encoding='utf-8',errors='replace')
assert 'Compatibility' in log and 'GTX 1650 SUPER' in log
summary={'source_baseline':'99a6e61cbfdb48e1791b1c85b5880beddc2a4b4b','native_windows_dll_sha256':'2ec0125d1b861655e391c9e75f7edeebac981959dd9e56a5ebb9123f2e6d0447','render_backend':'Godot 4.7.stable 5b4e0cb0f OpenGL Compatibility / GTX 1650 SUPER','parity':'Exact headless and graphical crop hashes and whole-world reset; native wet clay blocks one-cell throat with downstream oil challenge','bays':['wet open diagonal feed','dry no feed','wet blocked by a steel cell'],'receipts':{k:head[k] for k in keys},'capture_hashes':frames}
(d/'verification.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('PASS:',summary['parity'])
print('Final:',{k:v for k,v in reads[1600].items() if k!='opening'})

