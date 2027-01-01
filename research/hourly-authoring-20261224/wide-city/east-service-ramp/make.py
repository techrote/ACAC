from pathlib import Path
from hashlib import sha256
from struct import unpack_from
import json,sys
P=Path(__file__).resolve().parent
W,H=8192,512
BASE='f6e2ea6a21b74ea5afbbd880271a2eae7902127bfd63472d047784b370c5fedc'
FRAME='7f2df9df76ab485966f8608f09b817006d1cee2525f8283335cde622a3e62cac'
def h(b): return sha256(b).hexdigest()
def build(src):
 raw=(src/'candidate.play').read_bytes(); frame=(src/'candidate-frame.json').read_bytes()
 meta=json.loads((src/'candidate-setup.json').read_text(encoding='utf-8-sig')); before=json.loads(frame)
 assert h(raw)==meta['sha256']==BASE and h(frame)==FRAME and len(raw)==W*H*3
 assert len(meta['starting_setup']['actors'])==6 and len(meta['starting_setup']['edits'])==870
 new=bytearray(raw); cells=[]; tops=[]
 for x in range(7995,8096):
  top=324+(x-7995)*41//100; tops.append(top)
  # Slope is a thin structural connection, not a filled triangular slab.
  for y in range(top,top+5):
   q=3*(y*W+x); old=unpack_from('<H',raw,q)[0]
   if old==0:
    new[q:q+3]=bytes([62,0,0]);cells.append([x,y,0,62])
   else: assert old==62
  for y in range(top-10,top):
   assert unpack_from('<H',raw,3*(y*W+x))[0]==0
 assert unpack_from('<H',raw,3*(324*W+7994))[0]==62
 assert unpack_from('<H',raw,3*(365*W+8096))[0]==62
 # Make three visible rear-only struts following the ramp and preserve the prior machinery.
 added=[]
 for x in (8011,8040,8070):
  y=324+(x-7995)*41//100+5
  if y+5<365:
   added.extend([[x-2,y,5,365-y,50],[x,y,2,365-y,62],[x-5,362,11,3,62]])
 effect=[[x,324+(x-7995)*41//100+4,3,2,64] for x in (8005,8035,8065,8085)]
 doc=dict(before);doc.update(schema='wide-east-service-ramp-v1',parent_play_sha256=BASE,play_sha256=h(new),previous_rear_recipe_sha256=FRAME,note='Thin east service access ramp with rear-plane support. Prior floors and machinery unchanged.')
 doc['scripted_rectangles']=before['scripted_rectangles']+added;doc['effects_rectangles']=before['effects_rectangles']+effect
 updated=(json.dumps(doc,indent=2)+'\n').encode()
 for arm,play,f in [('stock',raw,frame),('candidate',new,updated)]:
  (P/(arm+'.play')).write_bytes(play);(P/(arm+'-frame.json')).write_bytes(f)
  (P/(arm+'-setup.json')).write_text(json.dumps(dict(meta,sha256=h(play)),indent=2)+'\n')
 recipe=dict(schema='wide-east-service-ramp-v1',extent=[W,H],parent_sha256=BASE,target_sha256=h(new),prior_frame_sha256=FRAME,frame_sha256=h(updated),changed_cells=len(cells),cells=cells,top_y=tops,added_scripted=added,added_effects=effect)
 (P/'recipe.json').write_text(json.dumps(recipe,indent=2)+'\n');print('STAGED',h(new),len(cells))
if __name__=='__main__':build(Path(sys.argv[1]))
