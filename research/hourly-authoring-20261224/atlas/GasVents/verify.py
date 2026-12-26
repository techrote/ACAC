from pathlib import Path
import hashlib, json, struct, sys

root = Path(sys.argv[1])
def read(path): return json.loads((root/path).read_text("utf-8-sig"))
def sha(data): return hashlib.sha256(data).hexdigest()
log=(root/"Render/native-render.log").read_text("utf-8-sig")
assert "GTX 1650 SUPER" in log and "Compatibility" in log
ticks=[0,16,48,112,192]
cases={}
for spec, head, render in zip(read("suite.json"), read("receipts.json"),
                              read("Render/visual-run-receipts.json"), strict=True):
    name=spec["label"]
    assert name==head["label"]==render["label"]
    raw=(root/spec["file"]).read_bytes()
    assert len(raw)==512*512*2 and sha(raw)==spec["sha256"]==head["input_sha256"]==render["input_sha256"]
    full=sha(b"".join(struct.pack("<I",v[0]) for v in struct.iter_unpack("<H",raw)))
    assert all(a[key]==full for a in (head,render)
               for key in ("initial_full_material_sha256","reset_full_material_sha256"))
    rows=head["reads"]
    assert rows==render["reads"] and head["reset"]==render["reset"]==rows[0]
    assert [row["tick"] for row in rows]==ticks and rows[0]["count"]==336
    assert all(row["water_cells"]==0 and row["hist"]["28"]==rows[0]["hist"]["28"] for row in rows)
    required=[(root/"Render"/f"{name}-t{t:02d}.png").read_bytes() for t in ticks]
    assert all(p[:8]==bytes.fromhex("89504e470d0a1a0a")
               and struct.unpack(">II",p[16:24])==(1440,900) for p in required)
    cases[name]=dict(material=spec["material"], input_sha256=spec["sha256"],reset_material_sha256=full,
        visible_cells=[r["count"] for r in rows],above_cap_cells=[r["above"] for r in rows],
        bounds=[r["bounds"] for r in rows],gas_mask_sha256=[r["body_sha256"] for r in rows],crop_sha256=[r["crop_sha256"] for r in rows],
        frame_sha256=list(map(sha,required)))
assert set(cases)=={"FuelGasSealed","FuelGasOpen","VapourSealed","VapourOpen"}
assert all(not any(cases[n]["above_cap_cells"]) for n in ("FuelGasSealed","VapourSealed"))
sealed, vented, vapour_sealed, vapour_vented = (cases[n] for n in
    ("FuelGasSealed","FuelGasOpen","VapourSealed","VapourOpen"))
assert sealed["visible_cells"] == vapour_sealed["visible_cells"] == vapour_vented["visible_cells"] == [336]*5
assert sealed["bounds"][-1][1] == 46 and sealed["bounds"][-1][3]<59
assert vented["above_cap_cells"][2]>0 and vented["bounds"][2][1]<42
assert 0<vented["visible_cells"][-1]<336
assert not any(vapour_vented["above_cap_cells"]) and vapour_vented["bounds"][-1][1]>=80
assert vapour_vented["gas_mask_sha256"] == vapour_sealed["gas_mask_sha256"]
print(json.dumps(dict(extent=[512,512],crop=[16,16,215,96],ticks=ticks,
    fixture_adapter="Workbench 047a8d743f8f",renderer="GTX 1650 SUPER Compatibility",
    native_captures=20,exact_graphical_headless_crop=True,exact_material_reset=True,cases=cases),indent=2))
