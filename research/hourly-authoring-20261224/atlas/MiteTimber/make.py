"""Matched native fictional Mite timber clearance witness."""
from pathlib import Path
from struct import pack
from hashlib import sha256
import argparse
SIZE=512
CASES=('mite_wood','mite_wall','wood_empty')
def plane(case):
    assert case in CASES
    p=bytearray(SIZE*SIZE*3)
    def rect(x,y,w,h,m):
        assert 0<=x<x+w<=SIZE and 0<=y<y+h<=SIZE
        for yy in range(y,y+h):
            i=(yy*SIZE+x)*3
            p[i:i+w*3]=pack('<HB',m,0)*w
    # The native 64-cell prior diagnostic fixture is translated to the
    # centre of the ordinary 512-cell Workbench named baseline.
    for x,y,w,h,m in [(8,16,1,24,1),(56,16,1,24,1),(8,39,49,1,1),(20,38,20,1,7 if case!='mite_wall' else 1)]:
        rect(x+224,y+224,w,h,m)
    if case!='wood_empty': rect(243,262,1,1,15)
    return bytes(p)
def generate(out):
    for c in CASES:
        d=out/c; d.mkdir(parents=True,exist_ok=True); b=plane(c)
        (d/'plane.v2').write_bytes(b); print(c,sha256(b).hexdigest())
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('out',type=Path);generate(a.parse_args().out)
