from pathlib import Path
from hashlib import sha256
from struct import pack
import json,argparse
CASES=json.loads(Path(__file__).with_name('cases.json').read_text())
SIZE=512
def plane(case):
    raw=bytearray(SIZE*SIZE*3)
    for x,y,w,h,m in CASES[case]:
        assert 0<=x<x+w<=SIZE and 0<=y<y+h<=SIZE
        for j in range(y,y+h):
            i=(j*SIZE+x)*3;raw[i:i+w*3]=pack('<HB',m,0)*w
    return bytes(raw)
def generate(out):
    for c in CASES:
        d=out/c;d.mkdir(parents=True,exist_ok=True)
        b=plane(c);(d/'plane.v2').write_bytes(b);print(c,sha256(b).hexdigest())
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('out',type=Path);generate(a.parse_args().out)

