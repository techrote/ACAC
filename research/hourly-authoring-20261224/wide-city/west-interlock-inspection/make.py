from pathlib import Path
from hashlib import sha256
import json,sys
P=Path(__file__).resolve().parent
W,H=8192,512
BASE='b32748ef7910c7c1af4001f20e17317d99864a882ae84f29dd4ccee4cf7f30b9'
FRAME='39e0f2f36f6233f1303c6d4f2bf58baa88b161e975be1556ebf099c4cdf29383'
def h(b):return sha256(b).hexdigest()
def build(src,trim=True):
 raw=(src/'candidate.play').read_bytes();frame=(src/'candidate-frame.json').read_bytes()
 meta=json.loads((src/'candidate-setup.json').read_text(encoding='utf-8-sig'));before=json.loads(frame)
 assert h(raw)==meta['sha256']==BASE and h(frame)==FRAME and len(raw)==W*H*3
 setup=meta['starting_setup']
 assert len(setup['actors'])==6 and len(setup['edits'])==870
 assert setup['equipment']['valves'][0]==[688,297,2,22]
 assert sum(len(before[f]) for f in ('scripted_rectangles','effects_rectangles'))==211
 # An actual steel canopy entirely above the open east approach; rear-only
 # posts and safety cues don't obstruct the narrow gate aperture or floor.
 new=bytearray(raw);cells=[]
 for y in range(284,288):
  for x in range(733,779):
   q=3*(y*W+x);assert raw[q:q+3]==bytes(3)
   new[q:q+3]=bytes([62,0,0]);cells.append([x,y,0,62])
 # The matched canopy-only native run stalls on the three-cell east
 # sill at x726.5. Remove two identical low jamb stubs, not the frame
 # above or the contiguous floor below. Gate cells stay exact.
 if trim:
  for x in (658,659,660,719,720,721):
   for y in range(317,320):
    q=3*(y*W+x);assert raw[q:q+3]==bytes((62,0,0))
    new[q:q+3]=bytes(3);cells.append([x,y,62,0])
 assert all(raw[3*(y*W+x):3*(y*W+x)+3]==bytes([58,0,0]) for x in (688,689) for y in range(297,319))
 added=[[733,288,3,31,50],[776,288,3,31,50],[737,292,36,3,49],[737,308,36,2,50],[646,305,8,2,50],[645,307,2,2,50],[647,309,2,2,50],[649,311,2,2,50],[651,313,2,2,50],[728,305,8,2,50],[730,307,2,2,50],[732,309,2,2,50],[734,311,2,2,50],[736,313,2,2,50]]
 effects=[[646,298,4,2,64],[730,298,4,2,64],[741,291,29,1,64]]
 doc=dict(before);doc.update(schema='wide-west-interlock-inspection-v1',parent_play_sha256=BASE,play_sha256=h(new),previous_rear_recipe_sha256=FRAME,note='West Interlock canopy, low sill clearance and rear cues; preserved existing valve and six actors.')
 doc['scripted_rectangles']=before['scripted_rectangles']+added
 doc['effects_rectangles']=before['effects_rectangles']+effects
 updated=(json.dumps(doc,indent=2)+'\n').encode()
 for arm,play,f in [('stock',raw,frame),('candidate',new,updated)]:
  (P/(arm+'.play')).write_bytes(play);(P/(arm+'-frame.json')).write_bytes(f)
  (P/(arm+'-setup.json')).write_text(json.dumps(dict(meta,sha256=h(play)),indent=2)+'\n',encoding='utf-8')
 r=dict(schema='wide-west-interlock-inspection-v1',extent=[W,H],parent_sha256=BASE,target_sha256=h(new),prior_frame_sha256=FRAME,frame_sha256=h(updated),changed_cells=len(cells),cells=cells,added_scripted=added,added_effects=effects)
 (P/'recipe.json').write_text(json.dumps(r,indent=2)+'\n',encoding='utf-8')
 print('STAGED',h(new),len(cells))
if __name__=='__main__':build(Path(sys.argv[1]),'--retain-sills' not in sys.argv[2:])
