from pathlib import Path
from hashlib import sha256
import json, sys
P=Path(__file__).resolve().parent
W,H=8192,512
BASE='ad23c81cb99b844a2e9f959822538ba3d26458805d0b2699e47b1695f4058a7f'
FRAME='e1df1163b8c3cfc0b2f772b885bba59dd991f9b984e5350868e21ff70620191c'
def h(b): return sha256(b).hexdigest()
def build(src):
    raw=(src/'candidate.play').read_bytes()
    frame=(src/'candidate-frame.json').read_bytes()
    meta=json.loads((src/'candidate-setup.json').read_text(encoding='utf-8-sig')); before=json.loads(frame)
    assert h(raw)==meta['sha256']==BASE and h(frame)==FRAME and len(raw)==W*H*3
    assert len(meta['starting_setup']['actors'])==6 and len(meta['starting_setup']['edits'])==870
    def cell(x,y): return raw[3*(y*W+x):3*(y*W+x)+3]
    empty=bytes(3); steel=bytes((62,0,0))
    new=bytearray(raw); cells=[]
    for x in range(7864,7882):
        for y in range(324,329):
            assert cell(x,y)==empty
            q=3*(y*W+x);new[q:q+3]=steel;cells.append([x,y,0,62])
        for y in range(310,324): assert cell(x,y)==empty
    for x in (7863,7882): assert cell(x,324)==steel
    # Existing lower sump aperture is untouched, not used as the upper bridge foundation.
    assert all(cell(x,365)==empty for x in range(7815,7847))
    # Legible bolt plates, lower web and handrail in the rear drawing plane only.
    added=[[7858,322,6,9,50],[7882,322,6,9,50],[7860,329,26,2,62],
           [7860,316,26,2,50],[7860,316,2,8,62],[7884,316,2,8,62],
           [7872,316,2,8,50]]
    for j in range(5):
        added.extend([[7864+j*2,330+j,3,2,50],[7880-j*2,330+j,3,2,50]])
    effect=[[7860,317,2,2,64],[7884,317,2,2,64]]
    doc=dict(before); doc.update(schema='wide-east-service-link-v1',parent_play_sha256=BASE,play_sha256=h(new),previous_rear_recipe_sha256=FRAME,
        note='Upper service link spans the isolated 18-cell floor break; lower sump remains open. Rear truss and handrail are presentation-only.')
    doc['scripted_rectangles']=before['scripted_rectangles']+added
    doc['effects_rectangles']=before['effects_rectangles']+effect
    updated=(json.dumps(doc,indent=2)+'\n').encode()
    for arm,play,f in [('stock',raw,frame),('candidate',new,updated)]:
        (P/(arm+'.play')).write_bytes(play);(P/(arm+'-frame.json')).write_bytes(f)
        (P/(arm+'-setup.json')).write_text(json.dumps(dict(meta,sha256=h(play)),indent=2)+'\n')
    recipe=dict(schema='wide-east-service-link-v1',extent=[W,H],parent_sha256=BASE,target_sha256=h(new),prior_frame_sha256=FRAME,frame_sha256=h(updated),
        changed_cells=len(cells),cells=cells,added_scripted=added,added_effects=effect)
    (P/'recipe.json').write_text(json.dumps(recipe,indent=2)+'\n')
    print('STAGED',h(new),len(cells))
if __name__=='__main__': build(Path(sys.argv[1]))
