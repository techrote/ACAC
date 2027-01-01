"""Matched fictional tree-support witness."""
from pathlib import Path
from struct import pack
from hashlib import sha256
import argparse
SIZE=512
CASES={'oak_soil':(167,56),'spire_soil':(168,56),'oak_wall':(167,1),'spire_wall':(168,1)}
def plane(case):
    seed,bed=CASES[case]
    p=bytearray(SIZE*SIZE*3)
    def rect(x,y,w,h,m):
        assert 0<=x<x+w<=SIZE and 0<=y<y+h<=SIZE
        for yy in range(y,y+h):
            i=(yy*SIZE+x)*3
            p[i:i+w*3]=pack('<HB',m,0)*w
    rect(176,340,160,24,bed)
    rect(175,364,162,4,1)
    rect(256,339,1,1,seed)
    return bytes(p)
def generate(out):
    for c in CASES:
        d=out/c;d.mkdir(parents=True,exist_ok=True);b=plane(c)
        (d/'plane.v2').write_bytes(b); print(c,sha256(b).hexdigest())
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('out',type=Path);generate(a.parse_args().out)

