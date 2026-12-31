from pathlib import Path
import hashlib,json,sys
p=Path(__file__).resolve().parent
old=Path(sys.argv[1])
raw=(old/'candidate.play').read_bytes()
meta=json.loads((old/'candidate-setup.json').read_text(encoding='utf-8-sig'))
sha=hashlib.sha256(raw).hexdigest()
assert sha==meta['sha256']=='d3d52d18ff58b00c6be2148b3d7819bc19ef74babc3ba50a90aff7646fb595d3'
assert len(raw)==8192*512*3 and len(meta['starting_setup']['actors'])==6
W=8192
def mat(x,y):return int.from_bytes(raw[(y*W+x)*3:(y*W+x)*3+2],'little')
near=[]
far=[]
def box(out,x,y,w,h,m):
 assert 5737<=x and x+w<=5914 and 270<=y and y+h<=350
 assert min(w,h)>0
 out.append([x,y,w,h,m])
def post(x):
 y=next(y for y in range(323,350) if mat(x,y)==62)
 assert 330<=y<=350
 box(near,x-5,305,12,5,50)
 box(near,x-2,310,5,y-310+2,50)
 box(near,x-1,310,2,y-310,62)
 box(near,x-5,y-2,12,4,62)
 for i in range(11):
  box(near,x+3+i,310+i,3,2,50)
  box(near,x-3-i,310+i,3,2,50)
 return [x,y]
# Dark rear columns are strictly behind the Play-plane walkway.
feet=[post(x) for x in [5774,5822,5868]]
# Guardrail and end caps are on a noncolliding near decorative plane.
for x in [5742,5774,5806,5838,5870,5906]:
 box(near,x,288,2,12,50)
 box(near,x-1,297,4,3,62)
box(near,5742,287,166,2,62)
box(near,5742,293,166,1,50)
# Corrected after actual viewport review: no suspended ornament without a Play attachment.
# Light ribbed baffles below the deck. Sparse and bounded.
for x in range(5750,5903,12):
 box(far,x,305,4,6,64)
recipe={'schema':'bounded-rear-strata-v1','extent':[8192,512],'parent_play_sha256':sha,'play_sha256':sha,'original_actors_preserved':True,'original_setup_stamps_preserved':True,'support_contact_coordinates':feet,'scripted_rectangles':near,'effects_rectangles':far,'presentation':{'enabled':True,'mode':'stack','parallax_strength':0.0,'fog_strength':0.08,'back_walls':'near'},'note':'Rear decorative framing only; no claim of physical support or collision.'}
(p/'frame-recipe.json').write_text(json.dumps(recipe,indent=2)+'\n',encoding='utf-8')
(p/'baseline.play').write_bytes(raw)
(p/'baseline-setup.json').write_text(json.dumps(meta,separators=(',',':')),encoding='utf-8')
print('frame rectangles',len(near),len(far),'actual feet',feet,'exact unchanged',sha)
