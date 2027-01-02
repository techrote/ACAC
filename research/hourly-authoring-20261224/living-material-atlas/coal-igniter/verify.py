from pathlib import Path
from hashlib import sha256
import json
d=Path(__file__).resolve().parent
def read(p):return json.loads(p.read_text(encoding='utf-8'))[0]
head, graphics=[read(p) for p in (d/'receipts.json',d/'Render/visual-run-receipts.json')]
keys=['label','input_sha256','initial_full_material_sha256','reset_full_material_sha256','reads','releases','reset']
assert {k:head[k] for k in keys}=={k:graphics[k] for k in keys}
assert sha256((d/'CoalIgniter.play').read_bytes()).hexdigest()==head['input_sha256']
assert head['initial_full_material_sha256']==head['reset_full_material_sha256']
assert head['reset']==head['reads'][0]
reads={x['tick']:x for x in head['reads']}
assert set(reads)=={0,96,160,240,320,480,520,600,760,1000}
assert reads[0]['steel']==[0,0,0] and reads[0]['bloom']==[68,68,68]
assert reads[480]['coal_receiver']==[479,0,0]
assert head['releases'][0]['tick']==160 and head['releases'][0]['erased_count']==200
after=head['releases'][1]['after']
assert head['releases'][1]['moved']==479 and after['furnace_coal']==[240,0,239]
assert after['coal_receiver']==[0,0,0] and after['fire']==[1,1,0]
assert after['ice']==[128]*3
assert reads[600]['steam']==[1,0,0] and reads[600]['ice']==[122,128,128] and reads[600]['water']==[28,0,0]
assert reads[1000]['water']==[57,0,0] and reads[1000]['ice']==[123,128,128]
assert reads[1000]['furnace_dust']==[0,0,0] and reads[1000]['furnace_coal']==[240,0,239]
assert reads[1000]['furnace_coal'][2]==239
frames={}
for t in (0,160,480,520,760,1000):
    b=(d/'Render'/f'CoalIgniter-t{t:02d}.png').read_bytes()
    assert b[:8]==b"\x89PNG\r\n\x1a\n" and len(b)>1000
    frames[t]={'sha256':sha256(b).hexdigest(),'size_bytes':len(b),'dimensions':[int.from_bytes(b[o:o+4],'big') for o in (16,20)]}
for logpath in (d/'Head.out',d/'Render/native-render.log'):
    log=logpath.read_text(encoding='utf-8',errors='replace')
    for receipt in ['CUT completed  200','HANDOFF 1002 completed  479','HANDOFF 1003 completed  479','HANDOFF 1004 completed  2']:
        assert receipt in log
log=(d/'Render/native-render.log').read_text(encoding='utf-8',errors='replace')
assert 'Compatibility' in log and 'GTX 1650 SUPER' in log
summary={'source_baseline':'99a6e61cbfdb48e1791b1c85b5880beddc2a4b4b','native_windows_dll_sha256':'2ec0125d1b861655e391c9e75f7edeebac981959dd9e56a5ebb9123f2e6d0447','render_backend':'Godot 4.7.stable 5b4e0cb0f OpenGL Compatibility / GTX 1650 SUPER','parity':'Exact headless and graphical crop hashes, native 479+479+2 metered batch readback and whole-world reset','bays':['240 recovered coal plus 1 Fire','no coal plus 1 Fire','239 recovered coal with no Fire'],'receipts':{k:head[k] for k in keys},'capture_hashes':frames}
(d/'verification.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('PASS: '+summary['parity'])

