"""Matched fictional Fungus timber colonization witness."""
from pathlib import Path
from struct import pack
from hashlib import sha256
import argparse
SIZE=512
CASES=('fungus_wood','fungus_wall','wood_empty')
def plane(case):
    assert case in CASES
    p=bytearray(SIZE*SIZE*3)
    def rect(x,y,w,h,m):
        assert 0<=x<x+w<=SIZE and 0<=y<y+h<=SIZE
        for yy in range(y,y+h):
            i=(yy*SIZE+x)*3
            p[i:i+w*3]=pack('<HB',m,0)*w
    for x,y,w,h,m in [(8,16,1,24,1),(56,16,1,24,1),(8,39,49,1,1),(20,30,20,9,7 if case!='fungus_wall' else 1)]:
        rect(x+224,y+224,w,h,m)
    if case!='wood_empty': rect(253,258,1,1,18)
    return bytes(p)
def generate(out):
    for c in CASES:
        d=out/c; d.mkdir(parents=True,exist_ok=True); b=plane(c)
        (d/'plane.v2').write_bytes(b); print(c,sha256(b).hexdigest())
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('out',type=Path);generate(a.parse_args().out)
