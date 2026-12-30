from pathlib import Path
from hashlib import sha256
import json
d=Path(__file__).resolve().parent
def read(p):return json.loads(p.read_text(encoding='utf-8'))[0]
head, graphics=[read(p) for p in (d/'receipts.json',d/'Render/visual-run-receipts.json')]
keys=['label','input_sha256','initial_full_material_sha256','reset_full_material_sha256','reads','releases','reset']
assert {k:head[k] for k in keys}=={k:graphics[k] for k in keys}
assert sha256((d/'SteelRelease.play').read_bytes()).hexdigest()==head['input_sha256']
assert head['initial_full_material_sha256']==head['reset_full_material_sha256']
assert head['reset']==head['reads'][0]
reads={x['tick']:x for x in head['reads']}
assert set(reads)=={0,96,160,240,320,480}
assert reads[0]['steel']==[0,0,0] and reads[0]['bloom']==[68,68,68]
assert reads[0]['coal_below_screen']==[0,0,0]
for t in (96,160):
    assert reads[t]['steel']==[68,68,0] and reads[t]['bloom']==[0,0,68]
    assert reads[t]['coal_below_screen']==[744]*3
    assert reads[t]['coal_receiver']==[0]*3
assert head['releases'][0]['tick']==160 and head['releases'][0]['erased_count']==200
assert head['releases'][0]['after']['steel']==[28,68,0] and head['releases'][0]['after']['bloom']==[0,0,28]
assert head['releases'][0]['after']['coal_receiver']==[0,0,0]
for t in (240,320,480):
    assert reads[t]['steel']==[28,68,0] and reads[t]['bloom']==[0,0,28]
    assert reads[t]['coal_below_screen']==[744]*3
    assert reads[t]['coal_receiver'][0]>400 and reads[t]['coal_receiver'][1:]==[0,0]
    assert reads[t]['lava_receiver'][0]>0 and reads[t]['lava_receiver'][1]>0 and reads[t]['lava_receiver'][2]==0
assert reads[480]['coal_receiver']==[479,0,0]
assert 'CUT completed  200' in (d/'Head.out').read_text(encoding='utf-8',errors='replace')
frames={}
for t in (0,160,240,480):
    b=(d/'Render'/f'SteelRelease-t{t:02d}.png').read_bytes()
    assert b[:8]==b"\x89PNG\r\n\x1a\n" and len(b)>1000
    frames[t]={'sha256':sha256(b).hexdigest(),'size_bytes':len(b),'dimensions':[int.from_bytes(b[o:o+4],'big') for o in (16,20)]}
log=(d/'Render/native-render.log').read_text(encoding='utf-8',errors='replace')
assert 'Compatibility' in log and 'GTX 1650 SUPER' in log
assert 'CUT completed  200' in log
summary={'source_baseline':'99a6e61cbfdb48e1791b1c85b5880beddc2a4b4b','native_windows_dll_sha256':'2ec0125d1b861655e391c9e75f7edeebac981959dd9e56a5ebb9123f2e6d0447','render_backend':'Godot 4.7.stable 5b4e0cb0f OpenGL Compatibility / GTX 1650 SUPER','parity':'Exact headless and graphical crop hashes, cut readback and full reset; native cut receipt changed 200 cells','bays':['hot formed plate cut and drain opened','hot formed plate intact and drain opened','cold bloom cut and drain opened; cold solid jacket stays'],'receipts':{k:head[k] for k in keys},'capture_hashes':frames}
(d/'verification.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('PASS: '+summary['parity'])

