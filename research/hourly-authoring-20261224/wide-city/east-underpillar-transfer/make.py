"""Guarded next east Play transition from proved 19:20 maintenance ascent."""
from pathlib import Path
import argparse,hashlib,json,struct
P=Path(__file__).resolve().parent; W,H=8192,512
PARENT='d6b3d9520e14e405fa89cced7ddad8cbd9bb0da4bf30a10ed28bc338223cdf7e'
def sha(b):return hashlib.sha256(b).hexdigest()
def generate(old):
 raw=(old/'candidate.play').read_bytes();meta=json.loads((old/'candidate-setup.json').read_text(encoding='utf-8-sig'))
 frame=(old/'frame-recipe.json').read_bytes(); assert len(raw)==W*H*3 and sha(raw)==meta['sha256']==PARENT
 assert len(meta['starting_setup']['actors'])==6 and len(meta['starting_setup']['edits'])==870
 b=bytearray(raw);rects=[]
 def mat(x,y):return struct.unpack_from('<H',raw,3*(y*W+x))[0]
 assert all(mat(x,323) in (1,62) for x in range(6400,6620))
 assert all(mat(x,266)==62 for x in range(6400,6436))
 assert all(mat(6483,y)==62 for y in range(230,252))
 assert all(mat(x,238)==62 for x in range(6537,6620))
 def box(x,y,w,h,m):
  assert 6450<=x<x+w<=6510 and 300<=y<y+h<=305
  for j in range(y,y+h):
   k=3*(j*W+x);assert raw[k:k+3*w]==b'\0'*(3*w),(x,j,w);assert b[k:k+3*w]==raw[k:k+3*w];b[k:k+3*w]=struct.pack('<HB',m,0)*w
  rects.append([x,y,w,h,m])
 box(6450,300,60,5,62) # continuous under-pillar transfer deck, not four floating islands
 # Preserve the unqualified east ascent as a future task; only proved deck.
 recipe={'schema':'bounded-play-schema2','extent':[W,H],'parent_sha256':PARENT,'target_sha256':sha(b),'rects':rects,'guard':[6450,300,60,5],'source_actors':6,'source_edit_stamps':870,'rear_recipe_sha256':sha(frame),'unchanged_parent_cells':True}
 (P/'transition-recipe.json').write_text(json.dumps(recipe,indent=2)+'\n');(P/'frame-recipe.json').write_bytes(frame)
 for name,plane in [('stock',raw),('candidate',b)]:
  (P/(name+'.play')).write_bytes(plane);(P/(name+'-setup.json')).write_text(json.dumps(dict(meta,sha256=sha(plane)),separators=(',',':')))
 print(json.dumps(recipe))
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('old',type=Path);generate(ap.parse_args().old)