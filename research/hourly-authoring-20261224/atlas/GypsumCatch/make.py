"""Generate four matched fictional CyberSand Workbench baselines."""
from hashlib import sha256
from pathlib import Path
from struct import pack
import argparse
SIZE=512
CASES=("wet_board","dry_board","wet_wall","wet_open")
WALL,WATER,PASTE,GYPSUM=1,3,20,107
def plane(case, thickness=3):
    assert case in CASES
    p=bytearray(SIZE*SIZE*3)
    def rect(x,y,w,h,m):
        assert 0<=x<x+w<=SIZE and 0<=y<y+h<=SIZE
        for yy in range(y,y+h):
            at=(yy*SIZE+x)*3
            p[at:at+w*3]=pack("<HB",m,0)*w
    for r in ((0,0,512,1),(0,511,512,1),(0,0,1,512),(511,0,1,512),(220,60,1,91),(291,60,1,91),(195,178,1,57),(316,178,1,57),(195,234,122,1)):
        rect(*r,WALL)
    if case!="dry_board": rect(222,80,68,20,WATER)
    if case in ("wet_board","dry_board"): rect(221,126,70,thickness,GYPSUM)
    if case=="wet_wall": rect(221,126,70,thickness,WALL)
    return bytes(p)
def generate(out, thickness=3):
    out.mkdir(parents=True,exist_ok=True)
    for case in CASES:
        data=plane(case, thickness)
        d=out/case
        d.mkdir(exist_ok=True)
        (d/"plane.v2").write_bytes(data)
        print(case,sha256(data).hexdigest())
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("out",type=Path)
    p.add_argument("--thickness", choices=(1,3), type=int, default=3)
    args=p.parse_args()
    generate(args.out,args.thickness)

