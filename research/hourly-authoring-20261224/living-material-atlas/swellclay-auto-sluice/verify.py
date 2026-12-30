from pathlib import Path
from hashlib import sha256
import json,sys

home=Path(sys.argv[1])
dest=Path(sys.argv[2])
ticks=[0,48,128,256,512,1024,1600,2200,2600,3000,4000,5000]
frames=[0,48,256,512,2600,4000,5000]
out={'source_baseline':'99a6e61cbfdb48e1791b1c85b5880beddc2a4b4b','native_windows_dll_sha256':'2ec0125d1b861655e391c9e75f7edeebac981959dd9e56a5ebb9123f2e6d0447','render_backend':'Godot 4.7.stable 5b4e0cb0f OpenGL Compatibility / GTX 1650 SUPER','fixtures':{}}

def read(p):return json.loads(p.read_text(encoding='utf-8'))[0]
def sha(p):return sha256(p.read_bytes()).hexdigest()
def clean(d):return {k:v for k,v in d.items() if k!='opening'}
for key,suffix in [('horizontal','SwellClayAutoSluice'),('single','SwellClayAutoSluiceSingle')]:
 p=home/f'ACAC-Atlas-20261230-1640-{suffix}'
 a=read(p/'receipts.json')
 assert a['label']==suffix
 assert a['input_sha256']==sha(p/(suffix+'.play'))
 assert a['reset_full_material_sha256']==a['initial_full_material_sha256'] and a['reset']==a['reads'][0]
 assert a['releases']==[] # no timed edits
 assert [r['tick'] for r in a['reads']]==ticks
 rows={r['tick']:r for r in a['reads']}
 assert rows[0]['clay']==[25,25,25] and rows[0]['swollen']==[0,0,0]
 assert rows[0]['water_in_feed']==([8,8,0] if key=='horizontal' else [1,1,0])
 assert rows[48]['swollen']==([44,47,0] if key=='horizontal' else [44,46,0])
 assert rows[48]['opening_swollen']==([19,22,0] if key=='horizontal' else [19,21,0])
 assert all(rows[t]['drain_gate']==[1,1,1] for t in ([0,48,128] if key=='horizontal' else [0,48,128,256]))
 for t in ticks:
  r=rows[t]
  assert r['oil']==[280]*3
  assert r['opening_water']==[0]*3
  assert r['opening_swollen']==[x.count(234) for x in r['opening']]
  assert r['opening_clay']==[x.count(233) for x in r['opening']]
  assert r['opening_empty']==[x.count(0) for x in r['opening']]
  assert r['water_catch']==[0,0,0]
  assert r['drain_gate'][1:]==[1,1] and r['catch_gate'][1:]==[12,12]
  assert r['cullet'][1:]==[0,0] and r['oil_received'][1]==0
  if t>=512:
   assert r['drain_gate']==[0,1,1]
   assert r['water_in_feed']==([8,9,0] if key=='horizontal' else [0,1,0])
  if t>=1024:
   assert r['catch_gate']==[0,12,12] and r['cullet']==[13,0,0]
  if t>=2600:
   assert r['opening_swollen'][0]==0 and r['opening_clay'][0]==0
   assert r['clay_catch'][0]==43 and r['oil_received'][0]>0
 assert rows[512]['catch_gate']==[12,12,12] and rows[512]['cullet']==[1,0,0]
 assert rows[5000]['opening_empty'][0]==97
 assert rows[5000]['oil_received'][2]>200
 assert 'LIVING_ATLAS_PASS' in (p/'Head.out').read_text(errors='replace')
 result={k:a[k] for k in ['label','input_sha256','initial_full_material_sha256','reset_full_material_sha256']}
 result['samples']=[clean(r) for r in a['reads']];result['releases']=a['releases']
 vis=p/'Render'/'visual-run-receipts.json'
 if vis.exists():
  b=read(vis);keys=set(a)-{'saved_path'}
  assert {k:a[k] for k in keys}=={k:b[k] for k in keys}, 'native/render mismatch'
  log=(p/'Render'/'native-render.log').read_text(errors='replace')
  assert 'Compatibility' in log and 'GTX 1650 SUPER' in log and 'LIVING_ATLAS_PASS' in log and 'LIVING_ATLAS_FAIL' not in log
  result['graphics_exact_parity']=True
  result['capture_hashes']={}
  for t in frames:
   img=p/'Render'/f'{suffix}-t{t:02d}.png'; data=img.read_bytes()
   assert data[:8]==b'\x89PNG\r\n\x1a\n'
   result['capture_hashes'][t]={'sha256':sha(img),'size_bytes':len(data),'dimensions':[int.from_bytes(data[o:o+4],'big') for o in (16,20)]}
 else:result['graphics_exact_parity']=False
 out['fixtures'][key]=result
dest.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print('PASS',[(k,v['samples'][-1]['oil_received'],v['graphics_exact_parity']) for k,v in out['fixtures'].items()])
