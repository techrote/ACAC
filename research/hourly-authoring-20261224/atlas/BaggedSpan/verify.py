from pathlib import Path
import hashlib, json, struct, sys

root = Path(sys.argv[1])
def read(name): return json.loads((root / name).read_text("utf-8-sig"))
def sha(raw): return hashlib.sha256(raw).hexdigest()
spec, head, gpu = map(read, ("suite.json", "receipts.json", "Render/visual-run-receipts.json"))
log = (root / "Render/native-render.log").read_text("utf-8-sig")
assert "GTX 1650 SUPER" in log and "Compatibility" in log
ticks = [0, 8, 32, 96, 192]
results = {}
for c, h, g in zip(spec, head, gpu, strict=True):
    label = c["label"]
    assert label == h["label"] == g["label"]
    raw = (root / c["file"]).read_bytes()
    assert len(raw) == 512 * 512 * 2 and sha(raw) == c["sha256"] == h["input_sha256"] == g["input_sha256"]
    plane = sha(b"".join(struct.pack("<I", entry[0]) for entry in struct.iter_unpack("<H", raw)))
    assert all(r[k] == plane for r in (h, g) for k in ("initial_full_material_sha256", "reset_full_material_sha256"))
    rows = h["reads"]
    assert rows == g["reads"] and h["reset"] == g["reset"] == rows[0]
    assert [row["tick"] for row in rows] == ticks
    assert all(row["count"] == 516 and row["water_cells"] == 0 for row in rows)
    assert rows[0]["bounds"] == [52, 44, 137, 49]
    imgs = [(root / "Render" / f"{label}-t{t:02d}.png").read_bytes() for t in ticks]
    assert all(img[:8] == bytes.fromhex("89504e470d0a1a0a") and struct.unpack(">II", img[16:24]) == (1440, 900) for img in imgs)
    results[label] = dict(material=c["material"], input_sha256=sha(raw), reset_material_sha256=plane,
        occupied_cells=[row["count"] for row in rows], bounds=[row["bounds"] for row in rows],
        centroid_y=[round(row["vertical_sums"][str(c["material"]) ] / row["count"], 3) for row in rows],
        unchanged_footprint=[row["body_sha256"] == rows[0]["body_sha256"] for row in rows],
        crop_sha256=[r["crop_sha256"] for r in rows], frame_sha256=list(map(sha, imgs)))
assert set(results) == {"LooseSand", "Sandbag", "Gabion", "Wall"}
assert results["LooseSand"]["bounds"][-1][3] >= 85
assert all(all(results[label]["unchanged_footprint"]) for label in ("Sandbag", "Gabion", "Wall"))
print(json.dumps(dict(extent=[512, 512], crop=[16, 16, 215, 96], ticks=ticks, fixture_adapter="Workbench 047a8d743f8f",
    renderer="GTX 1650 SUPER Compatibility", native_captures=20, exact_graphical_headless_crop=True,
    exact_material_reset=True, cases=results), indent=2))
