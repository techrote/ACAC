"""Check the complete physical and ordinary-layer Workbench receipts, not just markers."""
import json,sys
from pathlib import Path
from hashlib import sha256
from collections import Counter
from struct import unpack_from
p=Path(sys.argv[1]); runtime=Path(sys.argv[2])
def h(b):return sha256(b).hexdigest()
def read(path):return json.loads(path.read_text(encoding='utf-8-sig'))
r=read(p/'portal-recipe.json'); a=(p/'stock.play').read_bytes(); b=(p/'candidate.play').read_bytes()
assert h(a)==r['parent_sha256'] and h(b)==r['target_sha256'] and len(a)==len(b)==8192*512*3
assert h((p/'frame-recipe.json').read_bytes())==r['frame_sha256']=='818e3ae1a8480b2be698881cdd59e78c28ec99784703471bad6ee6da4858f4b9'
assert read(p/'stock-setup.json')['starting_setup']==read(p/'candidate-setup.json')['starting_setup']
edits={}
for x,y,w,k in r['cut_rects']:
 for yy in range(y,y+k):
  for xx in range(x,x+w):edits[(xx,yy)]=(53,0)
for x,y,w,k,m in r['steel_rects']:
 for yy in range(y,y+k):
  for xx in range(x,x+w):edits[(xx,yy)]=(53 if 6946<=xx<=6950 else 0,m)
assert len(edits)==r['changed_cells']==595
actual={}
for i in range(0,len(a),3):
 if a[i:i+3]!=b[i:i+3]:
  actual[((i//3)%8192,(i//3)//8192)]=(unpack_from('<H',a,i)[0],unpack_from('<H',b,i)[0])
assert actual==edits
counts=Counter(actual.values())
names={'candidate-upper':(True,5),'candidate-lower':(True,2),'stock-lower':(False,0)}
out={}
for n,(passed,phase) in names.items():
 j=read(p/n/'gallery.json'); assert j['passed']==passed and j['phase']==phase
 assert j['play_sha']==(r['target_sha256'] if n.startswith('candidate') else r['parent_sha256'])
 assert (j['saved_actor_count'],j['saved_edit_count'],j['rear_rectangles'])==(6,870,139)
 assert j['start']==[6600.0,305.0] and j['accepted']>0
 assert all(len(x)==8 for x in j['trace'])
 out[n]=j
assert out['stock-lower']['end'][0]<6946 and out['stock-lower']['ticks']>=900
assert out['candidate-lower']['marks'][0][2]>7040 and out['candidate-lower']['end'][0]<6885
assert all(not x[-1] for x in out['candidate-lower']['trace']+out['stock-lower']['trace'])
assert out['candidate-upper']['marks'][1][3]<299 and out['candidate-upper']['marks'][2][2]>6960
assert out['candidate-upper']['marks'][3][2]>7015 and out['candidate-upper']['end'][0]<6885
common=[(x,y) for x,y in zip(out['candidate-lower']['trace'],out['stock-lower']['trace']) if x[0]<=160]
assert len(common)>20 and all(x==y for x,y in common)
runtime_names=['Godot_v4.7-stable_win64_console.exe','godot/scripts/main.gd','godot/scripts/workbench_setup.gd','godot/scripts/player_acrobat_controller.gd','godot/scripts/depth/workbench_layer_document.gd','godot/scripts/depth/workbench_strata_controller.gd','godot/addons/cybersand_native/bin/cybersand_native.windows.x86_64.dll']
runtime_hashes={n:h((runtime/n).read_bytes()) for n in runtime_names}
assert runtime_hashes==read(Path(sys.argv[3]))['runtime']
visual={}
for n in ('candidate','stock'):
 f=p/(n+'-portal-visual')/'transition.png'
 if f.exists():
  log=(p/(n+'-portal-visual')/'native.log').read_text(encoding='utf-8-sig')
  assert 'WIDE_TRANSITION_STATIC_CAPTURE' in log and 'Compatibility' in log
  visual[n]={'hash':h(f.read_bytes()),'native_capture':True}
receipt={'schema':'wide-east-split-crossing-native-v1','runtime':runtime_hashes,'recipe':r,'transitions':[{ 'before':old,'after':new,'count':k} for (old,new),k in sorted(counts.items())], 'exact_unchanged_approach_samples':len(common),'arms':out,'native_static_capture':visual}
(p/'evidence.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
print('PASS exact changed cells',counts,'matched approach',len(common),'native arms',[(n,j['ticks'],j['passed']) for n,j in out.items()],'visual',list(visual))

