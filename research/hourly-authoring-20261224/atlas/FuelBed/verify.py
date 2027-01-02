from pathlib import Path
import hashlib, json, struct, sys

root=Path(sys.argv[1])
def read(name):
    return json.loads((root/name).read_text("utf-8-sig"))
def sha(raw):
    return hashlib.sha256(raw).hexdigest()

log=(root/"Render/native-render.log").read_text("utf-8-sig")
assert "GTX 1650 SUPER" in log and "Compatibility" in log
ticks=[0,8,32,96]
cases={}
for spec,head,render in zip(read("suite.json"),read("receipts.json"),
                             read("Render/visual-run-receipts.json"),strict=True):
    n=spec["label"]
    assert n==head["label"]==render["label"]
    raw=(root/spec["file"]).read_bytes()
    assert len(raw)==512*512*2 and sha(raw)==spec["sha256"]==head["input_sha256"]==render["input_sha256"]
    full=sha(b"".join(struct.pack("<I",c[0]) for c in struct.iter_unpack("<H",raw)))
    assert all(row[key]==full for row in (head,render)
               for key in ("initial_full_material_sha256","reset_full_material_sha256"))
    rows=head["reads"]
    assert rows==render["reads"] and head["reset"]==render["reset"]==rows[0]
    assert [r["tick"] for r in rows]==ticks and rows[0]["count"]==384
    assert all(r["water_cells"]==0 and r["hist"]["28"]==rows[0]["hist"]["28"] for r in rows)
    frames=[(root/"Render"/f"{n}-t{t:02d}.png").read_bytes() for t in ticks]
    assert all(p[:8]==bytes.fromhex("89504e470d0a1a0a")
               and struct.unpack(">II",p[16:24])==(1440,900) for p in frames)
    cases[n]=dict(material=spec["material"], input_sha256=spec["sha256"], reset_material_sha256=full,
                  visible_cells=[r["count"] for r in rows], bounds=[r["bounds"] for r in rows],
                  materials=[r["hist"] for r in rows],mask=[r["body_sha256"] for r in rows],
                  crop_sha256=[r["crop_sha256"] for r in rows],frame_sha256=list(map(sha,frames)))
assert set(cases)=={m+s for m in ("Coal","CharredTimber","Oil","Wall") for s in ("Fire","Cold")}
assert all(cases[n+"Fire"]["materials"][0]["6"]==160 for n in ("Coal","CharredTimber","Oil","Wall"))
assert all(all("6" not in h for h in cases[n+"Cold"]["materials"]) for n in ("Coal","CharredTimber","Oil","Wall"))
assert cases["WallFire"]["mask"]==cases["WallCold"]["mask"]
assert cases["OilFire"]["materials"][-1]["6"]>cases["WallFire"]["materials"][-1]["6"]
print(json.dumps(dict(extent=[512,512],crop=[16,16,215,96],ticks=ticks,
    fixture_adapter="Workbench 047a8d743f8f",renderer="GTX 1650 SUPER Compatibility",
    native_captures=32,exact_graphical_headless_crop=True,exact_material_reset=True,cases=cases),indent=2))
