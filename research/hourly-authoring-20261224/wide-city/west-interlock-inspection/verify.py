from pathlib import Path
from hashlib import sha256
import json,sys
P=Path(__file__).resolve().parent
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def h(b):return sha256(b).hexdigest()
def verify(runtime,parent,negative):
 r=read(P/'recipe.json'); raw=(parent/'candidate.play').read_bytes()
 c=(P/'candidate.play').read_bytes(); n=(negative/'candidate.play').read_bytes()
 assert h(raw)==r['parent_sha256'] and h(c)==r['target_sha256']
 changes={(x,y):(old,new) for x,y,old,new in r['cells']}
 roof={(x,y) for y in range(284,288) for x in range(733,779)}
 jamb={(x,y) for y in range(317,320) for x in (658,659,660,719,720,721)}
 assert len(changes)==202 and set(changes)==roof|jamb
 for q in range(0,len(raw),3):
  xy=((q//3)%8192,(q//3)//8192)
  if xy in changes:
   old,new=changes[xy]
   assert raw[q:q+3]==bytes([old,0,0]) and c[q:q+3]==bytes([new,0,0])
   assert n[q:q+3]==(raw[q:q+3] if xy in jamb else c[q:q+3])
  else:assert raw[q:q+3]==c[q:q+3]==n[q:q+3]
 m=read(parent/'candidate-setup.json');cm=read(P/'candidate-setup.json');nm=read(negative/'candidate-setup.json')
 assert m['starting_setup']==cm['starting_setup']==nm['starting_setup']
 setup=m['starting_setup'];assert len(setup['actors'])==6 and len(setup['edits'])==870 and setup['equipment']['valves'][0]==[688,297,2,22]
 old=read(parent/'candidate-frame.json');new=read(P/'candidate-frame.json')
 assert h((parent/'candidate-frame.json').read_bytes())==r['prior_frame_sha256'] and h((P/'candidate-frame.json').read_bytes())==r['frame_sha256']
 for field,added in [('scripted_rectangles','added_scripted'),('effects_rectangles','added_effects')]:assert new[field]==old[field]+r[added]
 positive=read(P/'candidate-upper/gallery.json');blocked=read(negative/'candidate-upper/gallery.json')
 assert positive['passed'] and positive['phase']==3
 assert not blocked['passed'] and blocked['phase']==2 and 724<blocked['end'][0]<728
 assert positive['play_sha']==h(c) and blocked['play_sha']==h(n)
 for d in (positive,blocked):
  assert d['start']==[628.0,310.0] and d['saved_actor_count']==6 and d['saved_edit_count']==870
  assert d['gate_before']['gate']==44 and d['gate_open']['empty']==44 and 660<d['closed_max_x']<688
  assert d['rear_rectangles']==228
 assert positive['gate_reclosed']['gate']==44 and positive['end'][0]<641
 assert any(row[1]==2 and row[2]<688 and row[6] for row in positive['trace'])
 prior=read(parent/'evidence.json')['runtime'];actual={p:h((runtime/p).read_bytes()) for p in prior};assert actual==prior
 def compact(a):
  d={k:v for k,v in a.items() if k!='trace'}
  d['trace_samples']=[row for row in a['trace'] if row[0]%30==0][:30]+a['trace'][-4:]
  return d
 receipt=dict(schema='wide-west-interlock-inspection-native-v1',recipe=r,runtime=actual,arms={'trimmed':compact(positive),'retained_sills':compact(blocked)},negative_play_sha256=h(n),native_renderer='headless only')
 (P/'evidence.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
 print('VERIFIED',positive['marks'],positive['gate_reclosed'],blocked['end'],len(changes))
if __name__=='__main__':verify(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
