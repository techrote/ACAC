from pathlib import Path
from hashlib import sha256
import json,sys
p=Path(sys.argv[1]); dest=Path(sys.argv[2])
ticks=[0,48,256,512,1024,1600,2200,2400,2500,2600,2700,2800,3000,3400,4000,5000]
frames=[0,512,2200,2600,2800,3400,5000]
def read(f):return json.loads(f.read_text(encoding='utf-8'))[0]
def sha(f):return sha256(f.read_bytes()).hexdigest()
def clean(x):return {k:v for k,v in x.items() if k!='opening'}
a=read(p/'receipts.json')
assert a['label']=='OilTriggeredSalt'
assert a['input_sha256']==sha(p/'OilTriggeredSalt.play')
assert a['initial_full_material_sha256']==a['reset_full_material_sha256'] and a['reset']==a['reads'][0]
assert a['releases']==[]
assert [r['tick'] for r in a['reads']]==ticks
rs={r['tick']:r for r in a['reads']}
assert rs[0]['clay']==[25,25,25] and rs[0]['salt']==[9,9,9] and rs[0]['secondary_water']==[56,56,56]
assert rs[48]['swollen']==[44,46,48] and rs[48]['opening_swollen']==[19,21,23]
assert rs[512]['drain_gate']==[0,1,0]
assert rs[1024]['catch_gate']==[0,12,0]
for t,r in rs.items():
 assert r['oil']==[280,280,280] and r['opening_water']==[0,0,0] and r['water_catch']==[0,0,0]
 assert r['opening_empty']==[c.count(0) for c in r['opening']]
 assert r['opening_swollen']==[c.count(234) for c in r['opening']]
 assert r['opening_clay']==[c.count(233) for c in r['opening']]
 assert r['oilfloat']==[20,20,20]
 assert r['oil_received'][1]==0 and r['sensor_oil_contact'][1]==0
 assert r['secondary_gate'][1:]==[1,1] and r['salt'][1:]==[9,9] and r['brine'][1:]==[0,0] and r['alloy_filings'][1:]==[0,0]
 if t<=2500:
  assert r['secondary_gate'][0]==1 and r['salt'][0]==9 and r['brine'][0]==0
 if t>=2600:
  assert r['secondary_gate'][0]==0 and r['salt'][0]==0 and r['brine'][0]==18 and r['alloy_filings'][0]==1
  assert r['opening_clay']==[0,0,0] and r['opening_swollen']==[0,21,0]
  assert r['oil_received'][0]>0 and r['oil_received'][2]>0
assert rs[2500]['oil_received']==[7,0,1] and rs[2500]['sensor_oil_contact']==[6,0,1]
assert rs[2600]['oil_received']==[12,0,10] and rs[2600]['sensor_oil_contact']==[12,0,10]
assert rs[5000]['oil_received']==[15,0,14] and rs[5000]['opening_empty']==[97,56,97] and rs[5000]['clay_catch']==[43,0,45]
assert rs[5000]['cullet']==[13,0,13]
assert 'LIVING_ATLAS_PASS' in (p/'Head.out').read_text(errors='replace')
out={'source_baseline':'99a6e61cbfdb48e1791b1c85b5880beddc2a4b4b','native_windows_dll_sha256':'2ec0125d1b861655e391c9e75f7edeebac981959dd9e56a5ebb9123f2e6d0447','checked_main':'2637f3f918acc20fa4a2419dce1502eefa1b90ab','matching_source_blobs':{'native/src/world_compound_kernels.inc':'133a0b32e66284a9d968c050496709eb73b5b416','native/src/world_expansion_kernels.inc':'ccaf83a4187e45e29f1e2d4a552ba6f8ae4da6fe','native/include/cybersand/interaction_rules.hpp':'8901760f80c8e57769dab8370607eb5586a9653f','materials/catalogue/catalogue.json':'52a7283b9db598717fcbda2884d9023bc49f19d7'},'workbench':{k:a[k] for k in ['label','input_sha256','initial_full_material_sha256','reset_full_material_sha256','releases']}}
out['workbench']['samples']=[clean(r) for r in a['reads']]
vis=p/'Render/visual-run-receipts.json'
if vis.exists():
 b=read(vis); keys=set(a)-{'saved_path'}
 assert {k:a[k] for k in keys}=={k:b[k] for k in keys}
 log=(p/'Render/native-render.log').read_text(errors='replace')
 assert 'Compatibility' in log and 'GTX 1650 SUPER' in log and 'LIVING_ATLAS_PASS' in log and 'LIVING_ATLAS_FAIL' not in log
 out['workbench']['graphics_exact_parity']=True; out['workbench']['capture_hashes']={}
 for t in frames:
  img=p/'Render'/f'OilTriggeredSalt-t{t:02d}.png'; data=img.read_bytes()
  assert data[:8]==b'\x89PNG\r\n\x1a\n'
  out['workbench']['capture_hashes'][t]={'sha256':sha(img),'size_bytes':len(data),'dimensions':[int.from_bytes(data[o:o+4],'big') for o in (16,20)]}
else:out['workbench']['graphics_exact_parity']=False
# Distinct isolated receiver-only native diagnostic; not a Workbench replay.
actual=json.loads((p/'probe_local.json').read_text())
localticks=[0,1,4,8,16,24,32,48,64,80,96,112,128,160,256,512]
assert [r['tick'] for r in actual]==localticks
def val(q):return [q['material'],q['state_a'],q['state_b']]
local={}
for r in actual:
 t=r['tick']; assert all(q['ok'] and q['completed_tick']==t for k in ('sensors','sensor_oil') for arm in r[k] for q in arm)
 assert all(q['ok'] and q['completed_tick']==t for k in ('bolt','lower_wire','upper_wire','cart_wire') for q in r[k])
 live=[sum(q['state_a']>=240 for q in arm) for arm in r['sensors']]
 contact=[sum(q['material']==16 for q in arm) for arm in r['sensor_oil']]
 assert all(q['material']==286 for arm in r['sensors'] for q in arm)
 assert live[1]==0 and contact[1]==0
 if t>=1: assert live[0]>0 and live[2]>0
 assert val(r['bolt'][1])==[253,0,0] and val(r['bolt'][2])==[253,0,0]
 assert r['upper_wire'][2]['state_a']==0 and r['cart_wire'][2]['state_a']==0
 local[t]={'oil_contact':contact,'live_sensors':live,'bolt':[val(q) for q in r['bolt']],'lower_wire':[val(q) for q in r['lower_wire']],'upper_wire':[val(q) for q in r['upper_wire']],'cart_wire':[val(q) for q in r['cart_wire']],'sensor_tuples':[[[q['x'],q['y'],*val(q)] for q in arm] for arm in r['sensors']]}
assert local[0]['oil_contact']==[15,0,15]
assert local[1]['live_sensors']==[16,0,16]
assert [x[1] for x in local[16]['lower_wire']]==[3,0,4]
assert [x[1] for x in local[32]['upper_wire']]==[4,0,0]
assert local[48]['bolt'][0]==[253,12,255] and local[64]['bolt'][0]==[253,4,255]
assert local[80]['bolt'][0]==[23,0,0] and local[96]['bolt'][0]==[0,0,0]
assert 'PROBE PASS' in (p/'probe_local.log').read_text(errors='replace')
out['receiver_only_native_probe']={'scope':'separate direct native World, finite 15 authored Oil contacts in intact+downstream-broken receivers, no upstream Oil stock; exact native stored tuples (material,state_a,state_b), not same Workbench simulation','input_sha256':sha(p/'OilFloatLocalProbe.play'),'samples':local}
dest.write_text(json.dumps(out,separators=(',',':'))+'\n',encoding='utf-8')
print('PASS Workbench',rs[5000]['oil_received'],rs[5000]['brine'],'render',out['workbench']['graphics_exact_parity'],'local exact tuples',len(local))
