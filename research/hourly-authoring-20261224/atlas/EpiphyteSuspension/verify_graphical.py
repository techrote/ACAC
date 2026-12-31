"""Verify actual Windows Workbench output against the pinned Linux native receipt.
No synthetic images or roster admission if a matched contract fails.
"""
import argparse
import hashlib
import json
from pathlib import Path
import struct
import subprocess

PIN = "8d24de345fb70859bb09fbfa2bc53853f54634f4"
WINDOWS_NATIVE_SHA256 = "4986bf6b1e39ce3829abd5a332409b93e9ead01b908b827555cda9bce8dc6496"
RAPIER_SHA256 = "8643a3178a1eb6ff66e298f4792d6b0db0811e0a7b5f6c4c277fc578b1bffd22"
TICKS = (0,128,512,1024,1025,1280,1536,2048)
CAPTURE = (0,128,1024,1025,1280,2048)
FIELDS = ("epiphyte_cells","original_host_wood_cells","wood_cells","feed_cells",
          "waste_cells","dust_cells","live_y_extent")
CASES = ("intact","cut","no_feed","no_host")

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def check(visual, source, headless):
    commit = subprocess.check_output(["git","-C",str(source),"rev-parse","HEAD"],text=True).strip()
    assert commit == PIN
    native = source / "godot/addons/cybersand_native/bin/cybersand_native.windows.x86_64.dll"
    rapier = source / "godot/addons/godot-rapier2d/bin/libgodot_rapier.windows.x86_64-pc-windows-msvc.dll"
    assert digest(native) == WINDOWS_NATIVE_SHA256
    assert digest(rapier) == RAPIER_SHA256
    expected = json.loads(headless.read_text(encoding="utf-8"))
    assert expected["engine_source_pin"] == PIN
    log = (visual/"native-render.log").read_text(encoding="utf-8",errors="replace")
    renderer_line = next((line.strip() for line in log.splitlines()
                          if "OpenGL" in line and "NVIDIA" in line), "")
    assert renderer_line, "Missing actual NVIDIA OpenGL renderer"
    assert "Godot Engine v4.7" in log
    assert "EPIPHYTE_GRAPH_FAIL" not in log and "SCRIPT ERROR:" not in log
    result = {}
    mismatches = []
    frames = []
    for case in CASES:
        assert "EPIPHYTE_GRAPH_PASS " + case in log, case
        row = json.loads((visual/(case+"-receipt.json")).read_text(encoding="utf-8"))
        assert row["case"] == case and row["cut_applied"] == (case=="cut")
        ref = expected["cases"][case]
        assert row["authored_sha256"] == ref["authored_sha256"]
        assert row["initial_and_reset_material_sha256"] == row["rows"][0]["material_sha256"]
        assert tuple(r["tick"] for r in row["rows"]) == TICKS
        for sample in row["rows"]:
            tick = sample["tick"]
            for field in FIELDS:
                if sample[field] != ref["samples"][str(tick)][field]:
                    mismatches.append({"case":case,"tick":tick,"field":field,
                                       "headless":ref["samples"][str(tick)][field],
                                       "graphical":sample[field]})
            if tick not in CAPTURE:
                continue
            path = visual/(f"{case}-t{tick:04}.png")
            raw = path.read_bytes()
            assert raw[:8] == b"\x89PNG\r\n\x1a\n" and raw[12:16]==b"IHDR"
            w,h=struct.unpack(">II",raw[16:24])
            assert w>=500 and h>=500 and len(raw)>1000
            frames.append({"case":case,"tick":tick,"frame_sha256":digest(path),"dimensions":[w,h]})
        result[case]=row
    for a,b in zip(result["intact"]["rows"],result["cut"]["rows"]):
        if a["tick"] <= 1024:
            assert a["material_sha256"] == b["material_sha256"], "pre-cut graphical mismatch"
    return dict(status="graphical_material_parity" if not mismatches else "graphical_counts_differ",
                engine_source_pin=commit, committed_windows_native_lfs_sha256=digest(native),
                committed_rapier_windows_lfs_sha256=digest(rapier),
                renderer=renderer_line, runtime="Godot 4.7 native Workbench",
                exact_comparison="224 named count/extent comparisons; full material ID reset verified, not wide visual-state byte equivalence",
                cases=result,frame_receipts=frames,headless_differences=mismatches)

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("visual",type=Path)
    p.add_argument("--source",required=True,type=Path)
    p.add_argument("--headless",required=True,type=Path)
    p.add_argument("--receipt",required=True,type=Path)
    a=p.parse_args()
    r=check(a.visual,a.source,a.headless)
    a.receipt.write_text(json.dumps(r,indent=2)+"\n",encoding="utf-8")
    print(r["status"],"mismatches",len(r["headless_differences"]),"frames",len(r["frame_receipts"]))
    if r["headless_differences"]:
        print(json.dumps(r["headless_differences"],indent=2))
        raise SystemExit(1)
