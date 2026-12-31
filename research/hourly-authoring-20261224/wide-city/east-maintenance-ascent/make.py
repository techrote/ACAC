"""Add one guarded Play transition, preserving exact prior STRATA and setup."""
from pathlib import Path
from hashlib import sha256
import argparse,json,struct
P=Path(__file__).resolve().parent
W,H=8192,512
PARENT="d3d52d18ff58b00c6be2148b3d7819bc19ef74babc3ba50a90aff7646fb595d3"
def generate(old):
    raw=(old/"baseline.play").read_bytes()
    meta=json.loads((old/"baseline-setup.json").read_text(encoding="utf-8-sig"))
    framed=json.loads((old/"frame-recipe.json").read_text(encoding="utf-8-sig"))
    assert len(raw)==W*H*3 and sha256(raw).hexdigest()==meta["sha256"]==framed["play_sha256"]==PARENT
    assert len(meta["starting_setup"]["actors"])==6 and len(meta["starting_setup"]["edits"])==870
    b=bytearray(raw);rects=[]
    def mat(x,y):return struct.unpack_from("<H",raw,(y*W+x)*3)[0]
    assert all(mat(x,323) in (1,62) for x in range(5951,6210))
    assert all(mat(5960,y)==1 for y in range(251,284))
    assert all(mat(x,247)==58 for x in range(6096,6173))
    assert all(mat(x,300)==62 for x in range(5900,5912))
    def box(x,y,w,h,m):
        assert 6000<=x<x+w<=6084 and 266<=y<y+h<=306
        for j in range(y,y+h):
            k=(j*W+x)*3
            assert raw[k:k+w*3]==b"\0"*(w*3),(x,j,w)
            assert b[k:k+w*3]==raw[k:k+w*3],(x,j,w)
            b[k:k+w*3]=struct.pack("<HB",m,0)*w
        rects.append([x,y,w,h,m])
    # Leave the previous catwalk and its eastern approach unchanged.
    # Three east-only landings rise from the old lower corridor.
    box(6000,300,38,5,62)
    box(6046,283,32,5,62)
    box(6068,266,16,5,62)
    # Fourth hop lands on the existing roof, without alteration there.
    d={"schema":"bounded-play-schema2","extent":[W,H],"parent_sha256":PARENT,"target_sha256":sha256(b).hexdigest(),"rects":rects,"guard":[6000,266,84,40],"source_actors":6,"source_edit_stamps":870,"unchanged_parent_cells":True,"rear_recipe_sha256":sha256((old/"frame-recipe.json").read_bytes()).hexdigest()}
    (P/"transition-recipe.json").write_text(json.dumps(d,indent=2)+"\n")
    (P/"frame-recipe.json").write_text(json.dumps(framed,indent=2)+"\n")
    for label,plane in [("stock",raw),("candidate",b)]:
        (P/(label+".play")).write_bytes(plane)
        (P/(label+"-setup.json")).write_text(json.dumps(dict(meta,sha256=sha256(plane).hexdigest()),separators=(",",":")))
    print(json.dumps(d))
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("old",type=Path);generate(ap.parse_args().old)

