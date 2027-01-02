"""Check native material readbacks, matched controls and exact reset receipts."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from struct import unpack_from
import argparse
import gzip
import json
import subprocess

from make import CASES, CUT_TICK, SIZE, TICKS, HOST, plane, WOOD, FEED, EPIPHYTE

PIN = "8d24de345fb70859bb09fbfa2bc53853f54634f4"
LIB_SHA256 = "132a5d154c14fccf8d9a7a8dab6a7d6d2bb860680dfa7262e37aacc854de7201"

def digest(b):
    return sha256(b).hexdigest()

def read_frames(path):
    data = path.read_bytes()
    frames = {}
    off = 0
    while off < len(data):
        assert len(data)-off >= 8
        tick, length = unpack_from("<II", data, off)
        off += 8
        assert tick not in frames and 0 < length <= len(data)-off
        raw = gzip.decompress(data[off:off+length])
        assert len(raw) == SIZE*SIZE*4
        frames[tick] = raw
        off += length
    assert tuple(frames) == TICKS
    return frames

def ids(raw):
    assert len(raw) == SIZE*SIZE*4
    return [lo + (hi<<8) for lo, hi in zip(raw[0::4], raw[2::4])]

def sample(raw):
    a = ids(raw)
    counts = Counter(a)
    x,y,w,h = HOST
    ys = [i//SIZE for i,m in enumerate(a) if m == EPIPHYTE]
    return dict(snapshot_sha256=digest(raw), epiphyte_cells=counts[EPIPHYTE],
                live_y_extent=[min(ys),max(ys)] if ys else None,
                original_host_wood_cells=sum(a[j*SIZE+i]==WOOD for j in range(y,y+h) for i in range(x,x+w)),
                wood_cells=counts[WOOD], feed_cells=counts[FEED], waste_cells=counts[140],
                dust_cells=counts[14])

def verify(out, engine, lib):
    commit = subprocess.check_output(["git","-C",str(engine),"rev-parse","HEAD"],text=True).strip()
    assert commit == PIN, commit
    native_sha = digest(lib.read_bytes())
    assert native_sha == LIB_SHA256, native_sha
    result = {}
    all_frames = {}
    for case in CASES:
        d = out / case
        authored = d.joinpath("plane.v2").read_bytes()
        assert authored == plane(case)
        expected_edit = [[CUT_TICK,*HOST,0]] if case == "cut" else []
        assert json.loads(d.joinpath("edits.json").read_text()) == expected_edit
        log = d.joinpath("run.log").read_text()
        assert "SUSPENSION PASS 2048 named save/reopen + exact fresh reset" in log
        assert "SUSPENSION FAIL" not in log and "ERROR:" not in log
        frames = read_frames(d / "frames.bin")
        all_frames[case] = frames
        assert ids(frames[0]) == [lo+(hi<<8) for lo,hi in zip(authored[0::3],authored[1::3])]
        reset = d.joinpath("frames.bin.reset.sha256").read_text().strip()
        assert reset == digest(frames[0])
        result[case] = dict(authored_sha256=digest(authored), initial_and_reset_snapshot_sha256=reset,
                            edit=expected_edit, samples={str(t):sample(f) for t,f in frames.items()})
    for t in TICKS:
        if t <= CUT_TICK:
            assert all_frames["intact"][t] == all_frames["cut"][t]
    i,c,n,h = [result[k]["samples"] for k in CASES]
    rows = lambda case,t: case[str(t)]
    assert rows(i,CUT_TICK)["epiphyte_cells"] > rows(n,CUT_TICK)["epiphyte_cells"] > 1
    assert rows(i,2048)["epiphyte_cells"] == rows(i,CUT_TICK)["epiphyte_cells"]
    assert all(row["original_host_wood_cells"]==384 for case in (i,n) for row in case.values())
    assert rows(c,1025)["original_host_wood_cells"]==0
    assert rows(c,1280)["epiphyte_cells"]==rows(c,2048)["epiphyte_cells"]==0
    assert rows(c,2048)["wood_cells"]>0 and rows(c,2048)["dust_cells"]>0
    assert all(rows(h,t)["epiphyte_cells"]==0 for t in TICKS[1:])
    assert rows(i,128)["feed_cells"]==0 and rows(i,128)["waste_cells"]==2
    return dict(status="native_headless_only", engine_source_pin=commit, committed_linux_native_lfs_sha256=native_sha,
                runtime="Godot 4.8 native headless (no graphical renderer, no Rapier)", schema=2,
                snapshot="wide native material/visual-state bytes, not an image", ticks=TICKS, cases=result,
                assertions="exact same fed geometry and pre-cut wide snapshots; live drape growth, no-feed reduction, no-host negative, deliberate host removal and retirement; exact authored named save/reopen and fresh native reset")
if __name__ == "__main__":
    a=argparse.ArgumentParser()
    a.add_argument("out",type=Path)
    a.add_argument("--engine",required=True,type=Path,help="Git checkout at exact pin")
    a.add_argument("--native-lib",required=True,type=Path,help="Linux .so used by the run")
    a.add_argument("--receipt",required=True,type=Path)
    x=a.parse_args()
    r=verify(x.out,x.engine,x.native_lib)
    x.receipt.write_text(json.dumps(r,indent=2)+"\n")
    print("PASS: matched support/feed/cut controls and all four exact fresh resets; no rendered claim")
