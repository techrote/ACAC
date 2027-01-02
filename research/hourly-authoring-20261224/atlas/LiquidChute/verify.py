"""Verify matched headless/graphical pocket receipts and record retained evidence."""
from pathlib import Path
import hashlib
import json
import struct
import sys

root = Path(sys.argv[1])
suite = json.loads((root / "suite.json").read_text())
head = json.loads((root / "receipts.json").read_text())
vis = json.loads((root / "Render/visual-run-receipts.json").read_text())
ticks = [0, 8, 32, 96]
verified = []
for case, a, b in zip(suite, head, vis, strict=True):
    assert a["label"] == b["label"] == case["label"]
    assert a["input_sha256"] == b["input_sha256"] == case["sha256"]
    assert a["initial_full_material_sha256"] == a["reset_full_material_sha256"]
    assert a["reset_full_material_sha256"] == b["initial_full_material_sha256"] == b["reset_full_material_sha256"]
    assert a["reset"] == b["reset"] == a["reads"][0] == b["reads"][0]
    assert a["reads"] == b["reads"]
    assert [r["tick"] for r in a["reads"]] == ticks
    frames = []
    for tick in ticks:
        png = (root / f"Render/{case['label']}-t{tick:02d}.png").read_bytes()
        assert png[:8] == b"\x89PNG\r\n\x1a\n"
        w, h = struct.unpack_from(">II", png, 16)
        assert w >= 500 and h >= 400
        frames.append(dict(tick=tick, size=[w, h], sha256=hashlib.sha256(png).hexdigest()))
    verified.append({k: v for k, v in a.items() if k != "saved_path"} | {"frames": frames})
assert [a["label"] for a in verified] == ["MercuryChute", "WaterChute", "StoneChute", "WallChute"]
mercury, water, stone, wall = [[r["receiver"] for r in a["reads"]] for a in verified]
assert mercury[1] == 0 < mercury[2] < mercury[3]
assert min(water[1:]) > 0 and not any(stone) and not any(wall)
log = (root / "Render/native-render.log").read_text(encoding="utf-8", errors="replace")
assert "Compatibility" in log and "GTX 1650 SUPER" in log
output = {"source": "047a8d743f8f362712f8b4ebbdf8de6c606a5ba2",
          "renderer": "Godot 4.7 OpenGL Compatibility / GTX 1650 SUPER",
          "extent": [512, 512], "matched_cases": verified}
path = Path(sys.argv[2])
path.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
for a in verified:
    print(a["label"], [(r["tick"], r["count"], r["receiver"], r["occupied"]) for r in a["reads"]])
