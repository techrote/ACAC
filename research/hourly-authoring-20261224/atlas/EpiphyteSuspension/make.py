"""Author four matched 512x512 fictional CyberSand hanging-plant test fixtures."""
from hashlib import sha256
from pathlib import Path
from struct import pack
import argparse
import json

SIZE = 512
TICKS = (0, 128, 512, 1024, 1025, 1280, 1536, 2048)
CUT_TICK = 1024
CASES = ("intact", "cut", "no_feed", "no_host")
HOST = (160, 78, 192, 2)
SEED = (256, 80)
WALL, WOOD, FEED, EPIPHYTE = 1, 7, 139, 193

def plane(case):
    assert case in CASES
    p = bytearray(SIZE * SIZE * 3)
    def rect(x, y, w, h, m):
        assert 0 <= x < x+w <= SIZE and 0 <= y < y+h <= SIZE
        for yy in range(y, y+h):
            at = (yy * SIZE + x)*3
            p[at:at+w*3] = pack("<HB", m, 0)*w
    for r in ((0,0,SIZE,1),(0,SIZE-1,SIZE,1),(0,0,1,SIZE),(SIZE-1,0,1,SIZE)):
        rect(*r, WALL)
    if case != "no_host":
        rect(*HOST, WOOD)
    rect(*SEED, 1, 1, EPIPHYTE)
    if case != "no_feed":
        rect(SEED[0]-1, SEED[1], 1, 1, FEED)
        rect(SEED[0]+1, SEED[1], 1, 1, FEED)
    return bytes(p)

def generate(out):
    out.mkdir(parents=True, exist_ok=True)
    for case in CASES:
        layout = plane(case)
        d = out / case
        d.mkdir(exist_ok=True)
        (d / "plane.v2").write_bytes(layout)
        (d / "edits.json").write_text(json.dumps([[CUT_TICK, *HOST, 0]] if case == "cut" else [])+"\n")
        print(case, sha256(layout).hexdigest())

if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("out", type=Path)
    generate(a.parse_args().out)
