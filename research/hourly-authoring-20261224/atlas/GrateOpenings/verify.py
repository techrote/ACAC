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
    assert all(row["count"] == c["reference_count"] and row["body_sha256"] == rows[0]["body_sha256"] for row in rows)
    assert rows[0]["water_cells"] == c["count_water"]
    right = [row["water_right"] for row in rows]
    assert right[0] == 0
    assert (right[-1] > 0) if label.endswith("Slotted") else not any(right)
    imgs = [(root / "Render" / f"{label}-t{t:02d}.png").read_bytes() for t in ticks]
    assert all(img[:8] == bytes.fromhex("89504e470d0a1a0a") and struct.unpack(">II", img[16:24]) == (1440, 900) for img in imgs)
    results[label] = dict(material=c["material"], divider_cells=c["reference_count"],
        input_sha256=sha(raw), reset_material_sha256=plane,
        right_occupied_cells=right, total_water_cells=[row["water_cells"] for row in rows],
        crop_sha256=[r["crop_sha256"] for r in rows], frame_sha256=list(map(sha, imgs)))
assert set(results) == {"ChainlinkSolid", "ChainlinkSlotted", "SteelPipeSolid", "SteelPipeSlotted"}
assert results["ChainlinkSlotted"]["right_occupied_cells"] == results["SteelPipeSlotted"]["right_occupied_cells"] == [0, 0, 54, 212, 317]
print(json.dumps(dict(extent=[512, 512], crop=[16, 16, 215, 96], ticks=ticks, fixture_adapter="Workbench 047a8d743f8f",
    renderer="GTX 1650 SUPER Compatibility", native_captures=20, exact_graphical_headless_crop=True,
    exact_material_reset=True, cases=results), indent=2))
