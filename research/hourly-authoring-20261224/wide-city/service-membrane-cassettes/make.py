from pathlib import Path
from hashlib import sha256
import json,sys,struct
P=Path(__file__).resolve().parent
W,H=8192,512
BASE='a5357c4937964c3b7885421ee615c3366cfb4495cab662f4ee8239a0369b935d'
FRAME='40f2d233aca542b2729358f25ece409c16379e92e350f224229628705355f420'
def h(b):return sha256(b).hexdigest()
def build(src):
 raw=(src/'candidate.play').read_bytes();f=(src/'candidate-frame.json').read_bytes()
 meta=json.loads((src/'candidate-setup.json').read_text());old=json.loads(f)
 assert h(raw)==meta['sha256']==BASE and h(f)==FRAME and len(raw)==W*H*3
 assert len(meta['starting_setup']['actors'])==6 and len(meta['starting_setup']['edits'])==870
 out=bytearray(raw);rects=[]
 def rect(x,y,w,ht,m):
  for yy in range(y,y+ht):
   for xx in range(x,x+w):
    q=3*(yy*W+xx);assert raw[q:q+3]==out[q:q+3]==bytes(3)
    out[q:q+3]=struct.pack('<HB',m,0)
  rects.append([x,y,w,ht,m])
 for x in (5804,5853):
  # The two counterpart game stock cassettes rest directly on the existing floor.
  rect(x,252,44,3,62);rect(x,255,2,43,62);rect(x+42,255,2,43,62);rect(x,298,44,2,62)
  rect(x+2,274,40,1,107)
 rect(5806,260,40,10,3)
 add=[[5806,256,40,3,50],[5855,256,40,3,50],[5810,282,32,1,49],[5859,282,32,1,49],[5810,294,32,2,49],[5859,294,32,2,49]]
 fx=[[5808,257,8,1,64],[5857,257,8,1,64]]
 doc=dict(old);doc.update(schema='wide-service-membrane-cassettes-v1',parent_play_sha256=BASE,play_sha256=h(out),previous_rear_recipe_sha256=FRAME,note='Paired game-material service cassettes, wet/dry comparator, no actor or route changes.')
 doc['scripted_rectangles']=old['scripted_rectangles']+add;doc['effects_rectangles']=old['effects_rectangles']+fx
 newf=(json.dumps(doc,indent=2)+'\n').encode()
 (P/'candidate.play').write_bytes(out);(P/'candidate-frame.json').write_bytes(newf)
 (P/'candidate-setup.json').write_text(json.dumps(dict(meta,sha256=h(out)),indent=2)+'\n',encoding='utf-8')
 (P/'recipe.json').write_text(json.dumps(dict(schema=doc['schema'],parent_sha256=BASE,prior_frame_sha256=FRAME,target_sha256=h(out),frame_sha256=h(newf),rects=rects,added_scripted=add,added_effects=fx),indent=2)+'\n')
 print(h(out),len(rects),sum(r[2]*r[3] for r in rects))
if __name__=='__main__':build(Path(sys.argv[1]))
