"""Verify the complete isolated map and native route receipts; never publish raw Play or save files."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
from struct import unpack_from
import json,sys
P=Path(sys.argv[1]); initial=Path(sys.argv[2]); runtime=Path(sys.argv[3])
def h(b):return sha256(b).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def materials(b,i):return unpack_from('<H',b,i)[0]
r=read(P/'catwalk-recipe.json')
raw=(P/'stock.play').read_bytes(); portal=(P/'portal.play').read_bytes(); cand=(P/'candidate.play').read_bytes()
assert len(raw)==len(portal)==len(cand)==8192*512*3
assert (h(raw),h(portal),h(cand))==(r['parent_sha256'],r['portal_control_sha256'],r['target_sha256'])
expected={(x,y):(o,n) for x,y,o,n in r['portal_cells']}
assert len(expected)==len(r['portal_cells'])
exp_bridge={(x,y):(0,62) for x in range(7600,7773) for y in range(324,329)}
assert not set(expected)&set(exp_bridge)
def delta(a,b):
 c={}
 for i in range(0,len(a),3):
  if a[i:i+3]!=b[i:i+3]:
   c[((i//3)%8192,(i//3)//8192)]=(materials(a,i),materials(b,i))
   assert b[i+2]==0
 return c
assert delta(raw,portal)==expected and delta(portal,cand)==exp_bridge
assert delta(raw,cand)==expected|exp_bridge and len(expected)+len(exp_bridge)==r['changed_cells']
meta=[read(P/(arm+'-setup.json')) for arm in ('stock','portal','candidate')]
assert meta[0]['starting_setup']==meta[1]['starting_setup']==meta[2]['starting_setup']
assert [m['sha256'] for m in meta]==[h(raw),h(portal),h(cand)]
assert (len(meta[0]['starting_setup']['actors']),len(meta[0]['starting_setup']['edits']))==(6,870)
a=(P/'stock-frame.json').read_bytes(); b=(P/'candidate-frame.json').read_bytes()
assert h(a)==h((P/'portal-frame.json').read_bytes())==r['prior_frame_sha256'] and h(b)==r['frame_sha256']
f,g=json.loads(a),json.loads(b)
assert g['scripted_rectangles']==f['scripted_rectangles']+r['added_scripted']
assert g['effects_rectangles']==f['effects_rectangles']+r['added_effects']
assert g['presentation']==f['presentation']
arms={}
for name,sha,passed,phase,rear in [
 ('candidate-upper',h(cand),True,5,179),
 ('portal-upper',h(portal),False,1,139),
 ('candidate-lower',h(cand),True,3,179)]:
 j=read(P/name/'gallery.json')
 assert j['play_sha']==sha and j['passed']==passed and j['phase']==phase,(name,j['passed'],j['phase'])
 assert (j['saved_actor_count'],j['saved_edit_count'],j['rear_rectangles'])==(6,870,rear)
 assert j['start']==[7040.0,310.0] and j['accepted']>0
 assert all(len(row)==8 for row in j['trace'])
 arms[name]=j
old=read(initial/'candidate-upper'/'gallery.json')
assert not old['passed'] and old['phase']==0 and 7502<old['end'][0]<7504 and old['ticks']>=1500
u=arms['candidate-upper']; p=arms['portal-upper']; lo=arms['candidate-lower']
assert u['marks'][1][2]>7605 and 310<u['marks'][1][3]<323
assert u['marks'][2][2]>7810 and 310<u['marks'][2][3]<323
assert u['marks'][-1][2]<7548
assert p['end'][1]>333 and p['end'][0]<7650
assert all(not x[-1] for x in lo['trace']) and lo['marks'][1][2]>7640 and lo['marks'][1][3]>345
assert lo['marks'][-1][2]<7548
common=[(x,y) for x,y in zip(u['trace'],p['trace']) if x[0]<=350]
assert len(common)>50 and all(x==y for x,y in common),len(common)
oldcommon=[(x,y) for x,y in zip(u['trace'],old['trace']) if x[0]<=300]
assert len(oldcommon)>50 and all(x==y for x,y in oldcommon)
runtime_names=['Godot_v4.7-stable_win64_console.exe','godot/scripts/main.gd','godot/scripts/workbench_setup.gd','godot/scripts/player_acrobat_controller.gd','godot/scripts/depth/workbench_layer_document.gd','godot/scripts/depth/workbench_strata_controller.gd','godot/addons/cybersand_native/bin/cybersand_native.windows.x86_64.dll']
identities={n:h((runtime/n).read_bytes()) for n in runtime_names}
assert identities==read(initial.parent/'wide-city-jan1-0320-splitportal'/'evidence.json')['runtime']
visual={}
cf=P/'candidate-portal-visual'/'transition.png'
if cf.exists():
 log=(cf.parent/'native.log').read_text(encoding='utf-8-sig')
 assert 'WIDE_TRANSITION_STATIC_CAPTURE' in log and 'Compatibility' in log
 visual={'sha256':h(cf.read_bytes()),'native_capture':True}
receipt=dict(schema='wide-east-altitude-bypass-native-v1',runtime=identities,recipe=r,transitions=[dict(before=o,after=n,count=c) for (o,n),c in sorted(Counter((expected|exp_bridge).values()).items())],exact_portal_control_approach_samples=len(common),exact_parent_approach_samples=len(oldcommon),initial_draft_failure=dict(sha256=h((initial/'candidate-upper'/'gallery.json').read_bytes()),end=old['end'],ticks=old['ticks'],accepted=old['accepted'],phase=old['phase']),arms=arms,native_static_capture=visual)
(P/'evidence.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
print('PASS exact',r['changed_cells'],'native arms',[(n,j['ticks'],j['passed']) for n,j in arms.items()], 'unchanged approach',len(common),len(oldcommon),'visual',bool(visual))
