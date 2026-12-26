from pathlib import Path
import json,hashlib,sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
def read(name): return json.loads((root/name).read_text('utf-8-sig'))
def sha(name): return hashlib.sha256((root/name).read_bytes()).hexdigest()
def pick(r):
 return {k:r[k] for k in ('play_sha','actors','pilot','start','finish','crossed','finish_tick','hop_cues','jump_receipt','min_x','max_y')}
delta=read('condensate.json')
assert delta['switchback_sha256']==sha('ascent.json')
native=read('NativeClear/roundtrip.json')
upper=read('UpperSafe/roundtrip.json')
render=read('RenderClear/roundtrip.json')
for r in (native,render,upper):
 assert r['pass'] and r['actors']==6 and r['pilot']==4 and r['start']=='(3242.0, 282.0)'
 assert r['crossed'][1][-1][2]>=3240
for r in (native,render):
 assert r['condensate_route'] and len(r['crossed'][0])==15 and len(r['crossed'][1])==16
 assert r['min_x']<=2355 and r['max_y']>=363 and r['hop_cues']>=3
 assert all(t[0]==1 for t in r['jump_receipt'])
assert upper['hop_cues']==2 and upper['max_y']<314
assert native['play_sha']==render['play_sha']==upper['play_sha']
png='RenderClear/01-condensate-return.png'
assert (root/png).read_bytes().startswith(bytes.fromhex('89504e470d0a1a0a'))
renderlog=(root/'RenderClear/native.log').read_text('utf-8-sig')
assert 'GTX 1650 SUPER' in renderlog and 'Compatibility' in renderlog
print(json.dumps(dict(delta_sha256=sha('condensate.json'),parent_sha256=delta['switchback_sha256'],renderer='GTX 1650 SUPER Compatibility',rendered_frame_sha256=sha(png),native=pick(native),rendered=pick(render),upper_control=pick(upper)),indent=2))
