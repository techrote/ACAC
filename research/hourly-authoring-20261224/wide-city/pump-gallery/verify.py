from pathlib import Path
import hashlib,json,sys
root=Path(sys.argv[1])
def file(name):
    return (root/name).read_bytes()
def load(name):
    return json.loads(file(name).decode('utf-8-sig'))
def sha(name):
    return hashlib.sha256(file(name)).hexdigest()
delta=load('pump.json')
assert delta['condensate_sha256']==sha('condensate.json')
native=load('NativeRamp/roundtrip.json')
render=load('RenderRamp/roundtrip.json')
for arm in (native,render):
    assert arm['pass'] and arm['pump_footing']
    assert arm['actors']==6 and arm['pilot']==4
    assert all(t[0]==1 for t in arm['jump_receipt'])
    assert arm['start']=='(3242.0, 282.0)'
    assert arm['crossed'][0][-1][0]==2140 and arm['crossed'][0][-1][3]<357
    assert arm['crossed'][1][-1][0]==3240
    assert len(arm['crossed'][0])==20 and len(arm['crossed'][1])==20
assert native['play_sha']==render['play_sha']
frame='RenderRamp/01-pump-gallery.png'
assert file(frame).startswith(bytes.fromhex('89504e470d0a1a0a'))
render_log=file('RenderRamp/native.log').decode('utf-8-sig')
assert 'GTX 1650 SUPER' in render_log and 'Compatibility' in render_log
fields=('play_sha','start','finish','finish_tick','actors','pilot','crossed','pump_footing','jump_receipt')
print(json.dumps(dict(recipe_sha256=sha('pump.json'),parent_recipe_sha256=delta['condensate_sha256'],
      framebuffer_sha256=sha(frame), renderer='GTX 1650 SUPER Compatibility',
      native={k:native[k] for k in fields}, rendered={k:render[k] for k in fields}),indent=2))
