from pathlib import Path
from hashlib import sha256
import json,sys
P=Path(__file__).resolve().parent;W,H=8192,512
BASE='9051d17af521ba1d948e1ea77572b71a6ace6730fb621b8b2a73389c5bac3162'
def sha(b):return sha256(b).hexdigest()
def gen(src,frame_src):
 raw=(src/'candidate.play').read_bytes(); meta=json.loads((src/'candidate-setup.json').read_text(encoding='utf-8-sig'))
 assert sha(raw)==meta['sha256']==BASE and len(raw)==W*H*3
 assert len(meta['starting_setup']['actors'])==6 and len(meta['starting_setup']['edits'])==870
 frame=frame_src.read_bytes(); assert sha(frame)=='818e3ae1a8480b2be698881cdd59e78c28ec99784703471bad6ee6da4858f4b9'; doc=json.loads(frame); assert len(doc['scripted_rectangles'])==124 and len(doc['effects_rectangles'])==15
 new=bytearray(raw); changes=[]
 def at(x,y):return 3*(y*W+x)
 def m(x,y):return int.from_bytes(raw[at(x,y):at(x,y)+2],'little')
 def cell(x,y,old,mat):
  q=at(x,y); assert m(x,y)==old and old!=mat
  new[q:q+3]=mat.to_bytes(2,'little')+b'\x00'; changes.append([x,y,old,mat])
 for x in range(6946,6951):
  for y in list(range(279,300))+list(range(305,323)): cell(x,y,53,0)
 for x in range(6910,6990):
  for y in range(300,305): cell(x,y,53 if 6946<=x<=6950 else 0,62)
 for x in range(6900,7000): assert m(x,323)==62
 assert len(changes)==595
 meta2=dict(meta); meta2['sha256']=sha(new)
 (P/'stock.play').write_bytes(raw);(P/'stock-setup.json').write_text(json.dumps(meta,indent=2)+'\n',encoding='utf-8')
 (P/'candidate.play').write_bytes(new);(P/'candidate-setup.json').write_text(json.dumps(meta2,indent=2)+'\n',encoding='utf-8')
 (P/'frame-recipe.json').write_bytes(frame)
 (P/'portal-recipe.json').write_text(json.dumps({'schema':'wide-east-split-crossing-v1','extent':[W,H],'parent_sha256':BASE,'target_sha256':sha(new),'frame_sha256':sha(frame),'cut_rects':[[6946,279,5,21],[6946,305,5,18]],'steel_rects':[[6910,300,80,5,62]],'source_atoms':{'actors':6,'edits':870,'rear':139},'changed_cells':len(changes),'unchanged_elsewhere':True},indent=2)+'\n',encoding='utf-8')
 print('candidate',sha(new),len(changes))
if __name__=='__main__':gen(Path(sys.argv[1]),Path(sys.argv[2]))
