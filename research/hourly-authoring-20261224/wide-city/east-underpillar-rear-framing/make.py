"""Retain admitted east transfer Play, add rear-only support composition."""
from pathlib import Path
from hashlib import sha256
import json,sys
P=Path(__file__).resolve().parent; W,H=8192,512
PARENT='9051d17af521ba1d948e1ea77572b71a6ace6730fb621b8b2a73389c5bac3162'
FRAME='6357bf570858fd130a0869bb9e2b0b0ed0ea1f31b8888c24d11337477f7df09f'
def sha(b):return sha256(b).hexdigest()
def generate(old):
    raw=(old/'candidate.play').read_bytes()
    setup=json.loads((old/'candidate-setup.json').read_text(encoding='utf-8-sig'))
    frame=(old/'frame-recipe.json').read_bytes()
    assert sha(raw)==setup['sha256']==PARENT and len(raw)==W*H*3
    assert sha(frame)==FRAME
    assert len(setup['starting_setup']['actors'])==6 and len(setup['starting_setup']['edits'])==870
    doc=json.loads(frame); prior_near=doc['scripted_rectangles']; prior_far=doc['effects_rectangles']
    assert len(prior_near)==92 and len(prior_far)==13
    def mat(x,y):return int.from_bytes(raw[3*(y*W+x):3*(y*W+x)+2],'little')
    near=[]; far=[]
    def box(out,x,y,w,h,m):
        assert 6450<=x<x+w<=6510 and 304<=y<y+h<=324
        assert m in (50,62,64)
        out.append([x,y,w,h,m])
    # Adapt the actual earlier catwalk's mounting plate, dark shaft, steel rib,
    # foot and stair-step brace vocabulary to this shorter lower passage.
    for x in (6464,6495):
        assert all(mat(xx,304)==62 for xx in range(x-8,x+9))
        assert all(mat(xx,323)==1 for xx in range(x-6,x+7))
        assert all(mat(xx,y)==0 for xx in range(x-8,x+9) for y in range(305,323))
        box(near,x-8,304,17,3,50)
        box(near,x-2,307,5,14,50)
        box(near,x-1,307,2,14,62)
        box(near,x-6,321,13,3,62)
        for i in range(6):
            box(near,x-8+i,307+i,3,2,50)
            box(near,x+6-i,307+i,3,2,50)
    # Sparse shallow underside baffles, not a visually solid wall.
    for x in (6475,6483):box(far,x,304,4,4,64)
    assert all(not (6450<=r[0]<6510) for r in prior_near+prior_far)
    doc['scripted_rectangles']=prior_near+near
    doc['effects_rectangles']=prior_far+far
    doc.update(parent_play_sha256=PARENT,play_sha256=PARENT,previous_rear_recipe_sha256=FRAME,
      support_contact_coordinates=doc['support_contact_coordinates']+[[6464,323],[6495,323]],
      note='Visual rear supports; no physical load, collision or engine changes.')
    (P/'frame-recipe.json').write_text(json.dumps(doc,indent=2)+'\n',encoding='utf-8')
    # No duplicate Play plane required: runner reads parent directly.
    receipt={'schema':'wide-east-transfer-rear-v1','extent':[W,H],'play_sha256':PARENT,
        'previous_frame_sha256':FRAME,'near_added':near,'effects_added':far,
        'source_donor':'existing 31 Dec inspection catwalk native material framing, adapted to 18-cell clearance',
        'prior_near_count':92,'prior_effect_count':13,'actors':6,'edit_stamps':870,
        'physical_support_claim':False,'foot_material':1,'deck_material':62}
    (P/'rear-delta.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
    print('NEW',len(near),len(far),'total',len(doc['scripted_rectangles'])+len(doc['effects_rectangles']))
if __name__=='__main__':generate(Path(sys.argv[1]))
