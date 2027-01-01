from pathlib import Path
from hashlib import sha256
from collections import Counter
from struct import unpack_from
import json,sys
P=Path(__file__).resolve().parent
W,H=8192,512
BASE='da763d5dc0b7a79a7eccde3e3e505cb7b02886eedf68ebc1c308e55698b38c3a'
FRAME='818e3ae1a8480b2be698881cdd59e78c28ec99784703471bad6ee6da4858f4b9'
def h(b):return sha256(b).hexdigest()
def build(src):
 raw=(src/'candidate.play').read_bytes()
 meta=json.loads((src/'candidate-setup.json').read_text(encoding='utf-8-sig'))
 frame=(src/'frame-recipe.json').read_bytes(); assert h(frame)==FRAME
 assert h(raw)==meta['sha256']==BASE and len(raw)==W*H*3
 assert len(meta['starting_setup']['actors'])==6 and len(meta['starting_setup']['edits'])==870
 before=json.loads(frame); assert len(before['scripted_rectangles'])==124 and len(before['effects_rectangles'])==15
 portal=bytearray(raw); cuts=[]; roof=[]
 for x in range(7502,7525):
  for y in range(311,323):
   q=3*(y*W+x); old=unpack_from('<H',raw,q)[0]
   if old!=0:
    assert old in (62,71);portal[q:q+3]=b'\0\0\0';cuts.append([x,y,old,0])
 # A new steel cap retains a walkable top edge rather than leaving a severed slope.
 for x in range(7504,7525):
  for y in range(309,311):
   q=3*(y*W+x); old=unpack_from('<H',raw,q)[0]
   if old==0:portal[q:q+3]=b'\x3e\0\0';roof.append([x,y,0,62])
   else:assert old==62
 new=bytearray(portal)
 for x in range(7600,7773):
  for y in range(324,329):
   q=3*(y*W+x); assert raw[q:q+3]==b'\0\0\0'
   new[q:q+3]=b'\x3e\0\0'
 # Exact ordinary east landing and western shoulder remain unchanged.
 for y in range(324,329):assert unpack_from('<H',raw,3*(y*W+7773))[0]==62
 assert unpack_from('<H',raw,3*(323*W+7561))[0]==62
 for x in range(7600,7773):
  # At least 11 empty vertical cells for the upper path.
  assert all(unpack_from('<H',raw,3*(y*W+x))[0]==0 for y in range(313,324))
  # Preserve existing accessible lower travel volume immediately beneath the new deck.
  if x<7740:assert all(unpack_from('<H',raw,3*(y*W+x))[0]==0 for y in range(329,336))
 additions=[]
 for x,bottom in [(7650,360),(7730,365)]:
  # Rear-plane support, not a new solid collision claim.
  additions.extend([[x-3,329,7,bottom-329,50],[x-1,329,3,bottom-329,62],[x-8,bottom-3,17,3,62],[x-8,329,17,3,62]])
  for i in range(7):
   additions.extend([[x-9+i,332+i,3,2,50],[x+7-i,332+i,3,2,50]])
 effects=[[x,330,4,3,64] for x in (7610,7657,7701,7744)]
 updated=dict(before)
 updated['schema']='wide-east-catwalk-rear-v1'
 updated['parent_play_sha256']=BASE;updated['play_sha256']=h(new)
 updated['previous_rear_recipe_sha256']=FRAME
 updated['scripted_rectangles']=before['scripted_rectangles']+additions
 updated['effects_rectangles']=before['effects_rectangles']+effects
 updated['note']='Non-colliding near-rear structural mounting for east altitude shortcut; original rear rectangles retained exactly.'
 frame2=(json.dumps(updated,indent=2)+'\n').encode()
 (P/'stock.play').write_bytes(raw)
 (P/'portal.play').write_bytes(portal)
 (P/'candidate.play').write_bytes(new)
 (P/'stock-setup.json').write_text(json.dumps(meta,indent=2)+'\n',encoding='utf-8')
 (P/'portal-setup.json').write_text(json.dumps(dict(meta,sha256=h(portal)),indent=2)+'\n',encoding='utf-8')
 (P/'candidate-setup.json').write_text(json.dumps(dict(meta,sha256=h(new)),indent=2)+'\n',encoding='utf-8')
 (P/'stock-frame.json').write_bytes(frame)
 (P/'portal-frame.json').write_bytes(frame)
 (P/'candidate-frame.json').write_bytes(frame2)
 r=dict(schema='wide-east-altitude-bypass-v1',extent=[W,H],parent_sha256=BASE,target_sha256=h(new),prior_frame_sha256=FRAME,frame_sha256=h(frame2),steel_rects=[[7600,324,173,5,62]],portal_control_sha256=h(portal),portal_cells=cuts+roof,changed_cells=865+len(cuts)+len(roof),original_actors=6,original_setup_stamps=870,original_rear_rectangles=139,added_scripted=additions,added_effects=effects)
 (P/'catwalk-recipe.json').write_text(json.dumps(r,indent=2)+'\n',encoding='utf-8')
 print('STAGED',h(new), 'portal',h(portal),len(cuts),len(roof),len(additions),len(effects))
if __name__=='__main__': build(Path(sys.argv[1]))
