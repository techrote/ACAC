from pathlib import Path
import hashlib,json,sys
root=Path(sys.argv[1])
def read(path):
    return json.loads((root/path).read_text("utf-8-sig"))
def sha(path):
    return hashlib.sha256((root/path).read_bytes()).hexdigest()
def pick(r):
    return {k:r[k] for k in ("play_sha","actors","pilot","start","finish","crossed","finish_tick","hop_cues","jump_receipt","max_y","pit_tick")}
native=read("NativeRetry/roundtrip.json")
upper=read("Upper/roundtrip.json")
render=read("RenderFinish/roundtrip.json")
delta=read("ascent.json")
assert delta["undercroft_sha256"]==sha("undercroft.json")
for r in (native,upper,render):
    assert r["pass"] and r["actors"]==6 and r["pilot"]==4 and r["start"]=="(3242.0, 282.0)"
    assert len(r["crossed"])==2 and r["crossed"][-1][-1][2]>=3240
for r in (native,render):
    assert len(r["crossed"][0])==10 and len(r["crossed"][1])==12 and r["hop_cues"]>=3
    assert r["max_y"]>=343 and r["pit_tick"]>=0
    assert all(t[0]==1 for t in r["jump_receipt"])
    assert all(any(lo<j[3]<hi for j in r["jump_receipt"]) for lo,hi in ((341,353),(324,335),(309,322)))
assert upper["hop_cues"]==2 and upper["max_y"]<314
assert native["play_sha"]==render["play_sha"]==upper["play_sha"]
frame="RenderFinish/02-climb-landing.png"
assert (root/frame).read_bytes().startswith(bytes.fromhex("89504e470d0a1a0a"))
log=(root/"RenderFinish/native.log").read_text("utf-8-sig")
assert "GTX 1650 SUPER" in log and "Compatibility" in log
print(json.dumps(dict(delta_sha256=sha("ascent.json"),parent_sha256=delta["undercroft_sha256"],
                      renderer="GTX 1650 SUPER Compatibility",rendered_ascent_frame_sha256=sha(frame),
                      lower_native=pick(native),lower_rendered=pick(render),upper_native=pick(upper)),indent=2))
