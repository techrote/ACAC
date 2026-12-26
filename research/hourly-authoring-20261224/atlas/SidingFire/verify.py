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
above = sys.argv[3] == "top"
control = "OilCheck" if above else "WoodControl"
expected = [name + condition for name in ("Cardboard","Cedar",control,"WallControl")
            for condition in ("Cold","Fire")]
assert [a["label"] for a in verified] == expected
by_label = {a["label"]: a for a in verified}
for case in suite:
    rows = by_label[case["label"]]["reads"]
    assert rows[0]["count"] == 384
    assert rows[0]["hist"].get("6",0) == case["fire_start"]
    assert all(0 <= row["count"] <= 384 for row in rows)
for label in ("CardboardCold","CardboardFire","CedarCold","CedarFire","WallControlCold","WallControlFire"):
    assert all(row["count"] == 384 for row in by_label[label]["reads"]), label
if above:
    for label in ("CardboardFire","CedarFire"):
        end = by_label[label]["reads"][-1]["hist"]
        assert end["6"] == 161 and end["4"] == 4, label
    oil_lit = by_label["OilCheckFire"]["reads"][-1]["hist"]
    oil_cold = by_label["OilCheckCold"]["reads"][-1]["hist"]
    assert oil_lit["6"] == 248 and oil_lit["4"] == 152
    assert "6" not in oil_cold and "4" not in oil_cold
    assert oil_lit["16"] == oil_cold["16"] == 384
else:
    for label in expected:
        samples = by_label[label]["reads"]
        assert all(row["hist"] == samples[0]["hist"] and row["count"] == samples[0]["count"] for row in samples), label
assert by_label["WallControlFire"]["reads"][-1]["hist"]["6"] == 160
log = (root / "Render/native-render.log").read_text(encoding="utf-8", errors="replace")
assert "Compatibility" in log and "GTX 1650 SUPER" in log
output = {"source": "047a8d743f8f362712f8b4ebbdf8de6c606a5ba2",
          "renderer": "Godot 4.7 OpenGL Compatibility / GTX 1650 SUPER",
          "extent": [512, 512], "matched_cases": verified}
path = Path(sys.argv[2])
path.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
for a in verified:
    print(a["label"], [(r["tick"], r["count"], r["fire_above_specimen"], r["hist"]) for r in a["reads"]])
