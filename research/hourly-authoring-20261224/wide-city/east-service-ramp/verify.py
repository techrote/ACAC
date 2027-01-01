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
 assert len(expected)==r['changed_cells']
 for q in range(0,len(a),3):
  x=(q//3)%8192;y=(q//3)//8192
  if (x,y) in expected:
   old,new=expected[x,y]
   assert a[q:q+3]==bytes([old,0,0]) and b[q:q+3]==bytes([new,0,0])
  else:assert a[q:q+3]==b[q:q+3]
 aa=read(P/'stock-setup.json');bb=read(P/'candidate-setup.json')
 assert aa['starting_setup']==bb['starting_setup']
 fa=read(P/'stock-frame.json');fb=read(P/'candidate-frame.json')
 assert h((P/'stock-frame.json').read_bytes())==r['prior_frame_sha256']
 assert h((P/'candidate-frame.json').read_bytes())==r['frame_sha256']
 for field, additions in [('scripted_rectangles','added_scripted'),('effects_rectangles','added_effects')]:assert fb[field]==fa[field]+r[additions]
 c=read(P/'candidate-upper'/'gallery.json');s=read(P/'stock-upper'/'gallery.json')
 assert c['passed'] and c['phase']==2 and not s['passed']
 assert c['saved_actor_count']==s['saved_actor_count']==6 and c['saved_edit_count']==s['saved_edit_count']==870
 assert c['play_sha']==h(b) and s['play_sha']==h(a)
 assert not any(t[-1] for t in c['trace']+s['trace'])
 assert c['marks'][0][0]=='lower arrival' and c['marks'][1][0]=='upper return'
 prior=read(prev/'evidence.json')['runtime']
 actual={v:h((runtime/v).read_bytes()) for v in prior}
 assert actual==prior
 capture=P/'candidate-portal-visual'/'transition.png'
 def compact(x):return {k:x[k] for k in ['passed','phase','arm','start','end','marks','accepted','ticks','saved_actor_count','saved_edit_count','play_sha','rear_rectangles']}
 receipt=dict(schema='wide-east-service-ramp-native-v1',recipe=r,runtime=actual,arms={'candidate':compact(c),'stock':compact(s)},last_control_trace=s['trace'][-5:],native_static_capture={'sha256':h(capture.read_bytes())} if capture.exists() else None)
 (P/'evidence.json').write_text(json.dumps(receipt,indent=2)+'\n')
 print('VERIFIED',json.dumps({n:compact(x) for n,x in [('candidate',c),('stock',s)]}))
if __name__=='__main__':verify(Path(sys.argv[1]),Path(sys.argv[2]))
