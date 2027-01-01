from pathlib import Path
from hashlib import sha256
from struct import unpack_from
import json,sys
P=Path(__file__).resolve().parent
def h(b):return sha256(b).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def verify(runtime,prev):
 r=read(P/'recipe.json');a=(P/'stock.play').read_bytes();b=(P/'candidate.play').read_bytes()
 assert h(a)==r['parent_sha256'] and h(b)==r['target_sha256']
 expected={(x,y): (old,new) for x,y,old,new in r['cells']}
 assert len(expected)==90 and set(expected)=={(x,y) for x in range(7864,7882) for y in range(324,329)}
 assert all(a[3*(365*8192+x):3*(365*8192+x)+3]==b[3*(365*8192+x):3*(365*8192+x)+3]==bytes(3) for x in range(7815,7847))
 assert len(expected)==r['changed_cells']
 for q in range(0,len(a),3):
  x=(q//3)%8192;y=(q//3)//8192
  if (x,y) in expected:
   old,new=expected[x,y]
   assert a[q:q+3]==bytes([old,0,0]) and b[q:q+3]==bytes([new,0,0])
  else:assert a[q:q+3]==b[q:q+3]
 aa=read(P/'stock-setup.json');bb=read(P/'candidate-setup.json')
 assert aa['starting_setup']==bb['starting_setup']==read(prev/'candidate-setup.json')['starting_setup']
 fa=read(P/'stock-frame.json');fb=read(P/'candidate-frame.json')
 assert h((P/'stock-frame.json').read_bytes())==r['prior_frame_sha256']
 assert h((P/'candidate-frame.json').read_bytes())==r['frame_sha256']
 for field, additions in [('scripted_rectangles','added_scripted'),('effects_rectangles','added_effects')]:assert fb[field]==fa[field]+r[additions]
 c=read(P/'candidate-upper'/'gallery.json');s=read(P/'stock-upper'/'gallery.json')
 assert c['passed'] and s['passed'] and c['phase']==s['phase']==2
 def gap_samples(x,phase):return [t for t in x['trace'] if t[1]==phase and 7864<=t[2]<7882]
 for phase in (0,1):
  cg=gap_samples(c,phase);sg=gap_samples(s,phase)
  assert cg and sg and all(t[6] for t in cg) and any(not t[6] for t in sg)
 assert c['marks'][0][0]==s['marks'][0][0]=='east upper arrival'
 assert c['marks'][1][0]==s['marks'][1][0]=='west upper return'
 assert c['start']==s['start']==[7811.0,310.0]
 assert c['rear_rectangles']==211 and s['rear_rectangles']==192
 assert c['saved_actor_count']==s['saved_actor_count']==6 and c['saved_edit_count']==s['saved_edit_count']==870
 assert c['play_sha']==h(b) and s['play_sha']==h(a)
 assert not any(t[-1] for t in c['trace']+s['trace'])
 assert c['marks'][0][0]=='east upper arrival' and c['marks'][1][0]=='west upper return'
 prior=read(prev/'evidence.json')['runtime']
 actual={v:h((runtime/v).read_bytes()) for v in prior}
 assert actual==prior
 capture=P/'candidate-portal-visual'/'transition.png'
 def compact(x):return {k:x[k] for k in ['passed','phase','arm','start','end','marks','accepted','ticks','saved_actor_count','saved_edit_count','play_sha','rear_rectangles']}
 receipt=dict(schema='wide-east-service-link-native-v1',recipe=r,runtime=actual,arms={'candidate':compact(c),'stock':compact(s)},gap_samples={n:{str(i):gap_samples(x,i) for i in (0,1)} for n,x in [('candidate',c),('stock',s)]},full_route_ticks={'candidate':c['ticks'],'stock':s['ticks']},native_static_capture={'sha256':h(capture.read_bytes()),'dimensions':list(unpack_from('>II',capture.read_bytes(),16)),'backend':'Compatibility/OpenGL','device':'GTX 1650 SUPER'} if capture.exists() else None)
 (P/'evidence.json').write_text(json.dumps(receipt,indent=2)+'\n')
 print('VERIFIED',json.dumps({n:compact(x) for n,x in [('candidate',c),('stock',s)]}))
if __name__=='__main__':verify(Path(sys.argv[1]),Path(sys.argv[2]))
