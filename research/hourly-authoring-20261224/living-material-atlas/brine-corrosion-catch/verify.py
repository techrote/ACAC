from pathlib import Path
from hashlib import sha256
import json,sys
p=Path(sys.argv[1]); dest=Path(sys.argv[2])
ticks=[0,48,512,1024,1600,2200,2500]+list(range(2600,2721,4))+[2840,3000,3200,3600,4000,5000,6000]
frames=[0,2200,2600,2640,2660,2680,2700,2720,4000,6000]
def read(f):return json.loads(f.read_text(encoding='utf-8'))[0]
def sha(f):return sha256(f.read_bytes()).hexdigest()
def clean(r):return {k:v for k,v in r.items() if k!='opening'}
a=read(p/'receipts.json')
assert a['label']=='BrineCorrosionCatchRefined'
assert a['input_sha256']==sha(p/'BrineCorrosionCatchRefined.play')=='3894119806f349ce028be0c073fefa91f19c1441f5f05f10876a58bbc1b1011a'
assert a['initial_full_material_sha256']==a['reset_full_material_sha256'] and a['reset']==a['reads'][0]
assert a['releases']==[]
assert [r['tick'] for r in a['reads']]==ticks
rs={r['tick']:r for r in a['reads']}
assert rs[0]['clay']==[25]*3 and rs[0]['salt']==[9]*3 and rs[0]['mesh']==[16]*3
assert rs[0]['secondary_water']==[56]*3
assert rs[48]['swollen']==[44,46,48]
assert rs[512]['drain_gate']==[0,1,0] and rs[1024]['catch_gate']==[0,12,0]
for t,r in rs.items():
 assert r['oil']==[280]*3 and r['opening_water']==[0]*3 and r['water_catch']==[0]*3
 assert r['opening_empty']==[c.count(0) for c in r['opening']]
 assert r['opening_swollen']==[c.count(234) for c in r['opening']]
 assert r['opening_clay']==[c.count(233) for c in r['opening']]
 assert r['oil_received'][1]==0 and r['sensor_oil_contact'][1]==0
 assert r['secondary_gate'][1:]==[1,1] and r['salt'][1:]==[9,9]
 assert r['mesh'][1:]==[16,16] and r['rust_lower'][1:]==[0,0]
 assert r['brine_upper'][1:]==[0,0] and r['brine_lower'][1:]==[0,0] and r['water_lower'][1:]==[0,0]
 assert r['active_bladder_cells'][1:]==[[284]*3]*2 and r['active_substrate_cells'][1:]==[[215]*3]*2
 assert r['protected_bladder']==[284]*3 and r['protected_substrate']==[215]*3
 if t<=2500:
  assert r['secondary_gate'][0]==1 and r['salt'][0]==9 and r['mesh'][0]==16 and r['brine_lower'][0]==0
 if t>=2600:
  assert r['secondary_gate'][0]==0 and r['alloy_filings'][0]==1
  assert r['opening_clay']==[0,0,0] and r['opening_swollen']==[0,21,0]
  assert r['oil_received'][0]>0 and r['oil_received'][2]>0
assert rs[2500]['oil_received']==[7,0,1]
assert rs[2600]['brine_upper']==[16,0,0] and rs[2600]['mesh']==[16]*3 and rs[2600]['brine_lower']==[0]*3
assert rs[2664]['mesh']==[11,16,16] and rs[2664]['rust_lower']==[3,0,0] and rs[2664]['brine_lower']==[0,0,0]
assert rs[2668]['mesh']==[7,16,16] and rs[2668]['rust_lower']==[9,0,0] and rs[2668]['brine_lower']==[16,0,0]
assert rs[2668]['active_bladder_cells'][0]==[284,106,284] and rs[2668]['active_substrate_cells'][0]==[215,214,215]
assert rs[2672]['active_bladder_cells'][0]==[106,106,106] and rs[2672]['active_substrate_cells'][0]==[214,214,214]
assert rs[2672]['rocksalt_any']==[3,0,0] and rs[2696]['rocksalt_any']==[1,0,0]
assert rs[2704]['rocksalt_any']==[0,0,0] and rs[2704]['salt']==[3,9,9] and rs[2704]['brine_lower']==[21,0,0]
r=rs[6000]
assert r['mesh']==[7,16,16] and r['rust_lower']==[9,0,0]
assert r['brine_upper']==[0,0,0] and r['brine_lower']==[21,0,0] and r['water_lower']==[44,0,0]
assert r['active_substrate_cells'][0]==[214,214,214] and r['oil_received']==[17,0,15]
assert 'LIVING_ATLAS_PASS' in (p/'Head.out').read_text(errors='replace')
out={'source_baseline':'99a6e61cbfdb48e1791b1c85b5880beddc2a4b4b','native_windows_dll_sha256':'2ec0125d1b861655e391c9e75f7edeebac981959dd9e56a5ebb9123f2e6d0447','checked_main':'41e13422886afcb719ee69adb9b3d3fb93af1736','matching_source_blobs':{'native/src/world_compound_kernels.inc':'133a0b32e66284a9d968c050496709eb73b5b416','native/src/world_expansion_kernels.inc':'ccaf83a4187e45e29f1e2d4a552ba6f8ae4da6fe','native/include/cybersand/interaction_rules.hpp':'8901760f80c8e57769dab8370607eb5586a9653f','materials/catalogue/catalogue.json':'52a7283b9db598717fcbda2884d9023bc49f19d7'},'workbench':{k:a[k] for k in ['label','input_sha256','initial_full_material_sha256','reset_full_material_sha256','releases']}}
out['workbench']['samples']=[clean(r) for r in a['reads']]
coarse=p.parent/'ACAC-Atlas-20261230-2040-BrineCorrosionCatch'/'receipts.json'
if coarse.is_file():
 c=read(coarse);assert c['input_sha256']==a['input_sha256'] and c['initial_full_material_sha256']==a['initial_full_material_sha256']
 for r in c['reads']:
  assert all(rs[r['tick']][k]==v for k,v in r.items())
 out['workbench']['coarse_replay_common_samples_exact']=len(c['reads'])
vis=p/'Render/visual-run-receipts.json'
if vis.exists():
 b=read(vis);keys=set(a)-{'saved_path'}
 assert {k:a[k] for k in keys}=={k:b[k] for k in keys}
 log=(p/'Render/native-render.log').read_text(errors='replace')
 assert 'Compatibility' in log and 'GTX 1650 SUPER' in log and 'LIVING_ATLAS_PASS' in log and 'LIVING_ATLAS_FAIL' not in log
 out['workbench']['graphics_exact_parity']=True;out['workbench']['capture_hashes']={}
 for t in frames:
  img=p/'Render'/f'BrineCorrosionCatchRefined-t{t:02d}.png';data=img.read_bytes()
  assert data[:8]==b'\x89PNG\r\n\x1a\n'
  out['workbench']['capture_hashes'][t]={'sha256':sha(img),'size_bytes':len(data),'dimensions':[int.from_bytes(data[o:o+4],'big') for o in (16,20)]}
else:out['workbench']['graphics_exact_parity']=False
actual=json.loads((p/'probe_local.json').read_text())
localticks=[0,1,4,8,16,32,48,64,96,112,128,144,160,192,224,256,384,512]
assert [r['tick'] for r in actual]==localticks
def val(q):return [q['material'],q['state_a'],q['state_b']]
local={}
for r in actual:
 t=r['tick']
 for k in ('mesh','above','below','bladder','substrate','protected'):
  assert all(q['ok'] and q['completed_tick']==t for arm in r[k] for q in arm)
 counts=[sum(q['material']==316 for q in arm) for arm in r['mesh']]
 max_a=[max((q['state_a'] for q in arm if q['material']==316),default=-1) for arm in r['mesh']]
 below=[sum(q['material']==24 for q in arm) for arm in r['below']]
 assert counts[1:]==[16,16] and max_a[1:]==[0,0] and below[1:]==[0,0]
 assert [[val(q) for q in arm] for arm in r['bladder'][1:]]==[[[284,0,0]]*3]*2
 assert [[val(q) for q in arm] for arm in r['substrate'][1:]]==[[[215,0,0]]*3]*2
 assert [[val(q) for q in arm] for arm in r['protected']]==[[[284,0,0],[215,0,0]]]*3
 local[t]={'mesh_counts':counts,'max_mesh_A':max_a,'brine_below_row':below,
  'mesh_tuples':[[[q['x'],q['y'],*val(q)] for q in arm] for arm in r['mesh']],
  'above_tuples':[[val(q) for q in arm] for arm in r['above']],
  'below_tuples':[[val(q) for q in arm] for arm in r['below']],
  'bladder':[[val(q) for q in arm] for arm in r['bladder']],
  'substrate':[[val(q) for q in arm] for arm in r['substrate']],
  'protected':[[val(q) for q in arm] for arm in r['protected']]}
assert local[4]['max_mesh_A']==[8,0,0] and local[64]['max_mesh_A']==[128,0,0] and local[112]['max_mesh_A']==[224,0,0]
assert local[128]['mesh_counts']==[5,16,16] and local[128]['brine_below_row']==[2,0,0]
assert [29,316,0] in local[128]['below_tuples'][0]
assert local[144]['mesh_counts']==[0,16,16] and local[144]['bladder'][0]==[[106,0,0]]*3 and local[144]['substrate'][0]==[[214,240,0]]*3
assert 'PROBE PASS' in (p/'probe_local.log').read_text(errors='replace')
out['local_native_probe']={'scope':'Separate direct native World with 56 authored Brine cells vs Water-only and insulated Brine; no upstream Oil. Exact stored tuple control, not full chain replay.','input_sha256':sha(p/'BareMeshLocalProbe.play'),'samples':local}
dest.write_text(json.dumps(out,separators=(',',':'))+'\n',encoding='utf-8')
print('PASS Workbench',rs[6000]['mesh'],rs[6000]['brine_lower'],rs[6000]['active_richloam'],'render',out['workbench']['graphics_exact_parity'],'local exact tuples',len(local))
