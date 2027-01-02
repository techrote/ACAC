"""Matched fictional CyberSand seed-spore bed and inert controls."""
from hashlib import sha256
from pathlib import Path
from struct import pack
import argparse
SIZE=512
CASES=('timber_spores','wall_spores','timber_empty')
WALL,WOOD,MYCELIUM,SPORE,WASTE=1,7,155,156,140

def plane(case):
    assert case in CASES
    p=bytearray(SIZE*SIZE*3)
    def rect(x,y,w,h,m):
        assert 0<=x<x+w<=SIZE and 0<=y<y+h<=SIZE
        for yy in range(y,y+h):
            at=(yy*SIZE+x)*3
            p[at:at+w*3]=pack('<HB',m,0)*w
    # Static outer shell, two deep side columns, and a lower catch.
    for r in ((0,0,512,1),(0,511,512,1),(0,0,1,512),(511,0,1,512),
              (190,72,2,150),(321,72,2,150),(190,220,133,2),
              (205,146,10,3),(297,146,10,3)):
        rect(*r,WALL)
    rect(215,146,82,3,WOOD if case!='wall_spores' else WALL)
    if case!='timber_empty':
        for x in range(222,292,7): rect(x,128,1,1,SPORE)
    return bytes(p)

def generate(out):
    for case in CASES:
        data=plane(case); dst=out/case; dst.mkdir(parents=True,exist_ok=True)
        (dst/'plane.v2').write_bytes(data); print(case,sha256(data).hexdigest())
if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('out',type=Path);generate(parser.parse_args().out)