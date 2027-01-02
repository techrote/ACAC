from pathlib import Path
from hashlib import sha256,sha1
import json,sys,base64,struct
P=Path(__file__).resolve().parent
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def h(b):return sha256(b).hexdigest()
src,runtime=map(Path,sys.argv[1:3])
r=read(P/'recipe.json')
a=(src/'candidate.play').read_bytes();b=(P/'candidate.play').read_bytes()
assert h(a)==r['parent_sha256'] and h(b)==r['target_sha256']
expected={}
for x,y,w,ht,m in r['rects']:
 for yy in range(y,y+ht):
  for xx in range(x,x+w):
   q=3*(yy*8192+xx);assert q not in expected;expected[q]=struct.pack('<HB',m,0)
assert len(expected)==1264
for q in range(0,len(a),3):
 if q in expected:assert a[q:q+3]==bytes(3) and b[q:q+3]==expected[q]
 else:assert a[q:q+3]==b[q:q+3]
assert read(src/'candidate-setup.json')['starting_setup']==read(P/'candidate-setup.json')['starting_setup']
prior=read(src/'candidate-frame.json');new=read(P/'candidate-frame.json')
assert h((src/'candidate-frame.json').read_bytes())==r['prior_frame_sha256']
assert h((P/'candidate-frame.json').read_bytes())==r['frame_sha256']
for f,k in [('scripted_rectangles','added_scripted'),('effects_rectangles','added_effects')]:assert new[f]==prior[f]+r[k]
pins=read(src/'evidence.json')['runtime']
assert {k:h((runtime/k).read_bytes()) for k in pins}==pins
native=read(P/'candidate-upper/gallery.json')
assert native['passed'] and native['reset_equal'] and native['actors']==6 and native['edits']==870 and native['rear_count']==236
assert native['full_saved_play_sha256']==h(b)
assert [s['tick'] for s in native['samples']]==[0,32,128,256]
assert [s['left_board'] for s in native['samples']]==[40,21,3,1]
assert [s['left_catch_paste'] for s in native['samples']]==[0,19,37,39]
assert all(s['right_board']==40 and s['right_water']==0 and s['right_paste']==0 for s in native['samples'])
assert native['samples'][-1]['left_catch_water']==414
receipt=dict(schema='wide-service-membrane-native-v1',recipe=r,runtime=pins,native=native,prior_recipe_blob='72220dabc05be390a5feee238e0411e33be2c64b',qualification='native CPU-headless, exact full authored save/reopen and local native material reset, no graphics or route')
(P/'evidence.json').write_text(json.dumps(receipt,indent=2)+'\n')
prefix='research/hourly-authoring-20261224/wide-city/service-membrane-cassettes/'
files=[]
for n in ('README.md','make.py','recipe.json','route.gd','run.ps1','verify.py','evidence.json'):
 # retain the exact executed bytes of recipe/native witness/runner, including original UTF8 BOM where present
 b=(P/n).read_bytes()
 files.append(dict(path=prefix+n,mode='100644',base_blob=None,git_blob_sha=sha1(('blob %d\0'%len(b)).encode()+b).hexdigest(),sha256=h(b),content_base64=base64.b64encode(b).decode(),size=len(b)))
m=dict(repository='techrote/ACAC',pr=2,branch='dot/acac-review-archive-20261224',base='7b11059b7fde5a635f771e28ef04e5ee57c13993',qualification=receipt['qualification'],files=files)
p=P/'service-membrane-source-manifest.json';p.write_text(json.dumps(m,separators=(',',':')),encoding='utf-8')
print('VERIFIED',len(expected),len(pins),p.stat().st_size,h(p.read_bytes()))
for f in files:print(f['path'],f['git_blob_sha'])
