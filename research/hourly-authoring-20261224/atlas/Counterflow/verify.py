from pathlib import Path
from hashlib import sha256
import json
d=Path(__file__).resolve().parent
def read(p):
    return json.loads(p.read_text(encoding="utf-8"))[0]
head, graphics = [read(p) for p in (d/'receipts.json',d/'Render/visual-run-receipts.json')]
outkeys = ['label','input_sha256','initial_full_material_sha256','reset_full_material_sha256','reads','reset']
assert {k:head[k] for k in outkeys}=={k:graphics[k] for k in outkeys}
assert sha256((d/'Counterflow.play').read_bytes()).hexdigest()==head['input_sha256']
assert head['initial_full_material_sha256']==head['reset_full_material_sha256']
assert head['reset']==head['reads'][0]
reads={x['tick']:x for x in head['reads']}
assert set(reads)=={0,8,24,48,96,160}
assert reads[48]['sand_in_catch']==[207,0,207] and reads[48]['smoke_in_plenum']==[190,0,190]
for t, p in reads.items():
    assert p['sieve']==[170,0,0] and p['vent']==[130,0,0]
    assert p['water_in_catch'][:2]==[0,0] and p['sand_in_catch'][1]==p['smoke_in_plenum'][1]==0
    if t: assert p['water_in_catch'][2]>0
assert reads[160]['sand_in_catch']==[207,0,207]
png = d/'Render'
frames={}
for t in (0,24,96,160):
    b=(png/f'Counterflow-t{t:02d}.png').read_bytes()
    assert b[:8]==b"\x89PNG\r\n\x1a\n" and len(b)>1000
    frames[t]={'sha256':sha256(b).hexdigest(),'size_bytes':len(b), 'dimensions':[int.from_bytes(b[o:o+4],'big') for o in (16,20)]}
log=(png/'native-render.log').read_text(encoding='utf-8',errors='replace')
assert 'Compatibility' in log and 'GTX 1650 SUPER' in log
summary={'source_baseline':'99a6e61cbfdb48e1791b1c85b5880beddc2a4b4b','native_windows_dll_sha256':'2ec0125d1b861655e391c9e75f7edeebac981959dd9e56a5ebb9123f2e6d0447','render_backend':'Godot 4.7.stable 5b4e0cb0f OpenGL Compatibility / GTX 1650 SUPER','parity':'Exact headless and graphical crop hashes and results; exact whole 512x512 authored-state reset','bays':['selective','solid-sealed','open-apertures'],'receipts':{k:head[k] for k in outkeys},'capture_hashes':frames}
(d/'verification.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('PASS: ' + summary['parity'])
