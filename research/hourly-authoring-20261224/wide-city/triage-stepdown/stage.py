from pathlib import Path
import hashlib,json,struct,sys
p=Path(sys.argv[1]);old=Path(sys.argv[2])
pins = {
 'wide-room-band.json': '6bbb3ed1ec060bbd6909d9bef9b2677ca0e4bda340f6c1b1aa2ba952f7b5f8ea',
 'wide-east-rear.json': '62d306d21a6297fe50438a53e58f816d50eed0fa26ee2f772b3f4279eab25f7a',
}
def read(f):
 data=(old/f).read_bytes()
 if hashlib.sha256(data).hexdigest()!=pins[f]:
  raise ValueError(f'Wrong input digest: {f}')
 return json.loads(data.decode('utf-8-sig'))
raw=(old/'wide-play.u16').read_bytes(); digest=hashlib.sha256(raw).hexdigest()
if len(raw)!=8192*512*2 or digest!='9b2af2e11b021693c0608d18983bdecf73eeaf389b830bb108cb6dab8ee2727a':
 raise ValueError('Wrong Wide Play size or digest')
band=read('wide-room-band.json'); rear=read('wide-east-rear.json')
layers={x['id']:x for x in band['planes']}
occupied={}
for n in ['background','effects','scripted']:
 for x,y,w,h,m in layers[n]['rectangles']:
  for gy in range(max(y,248),min(y+h,323)):
   for gx in range(max(x+4608,5290),min(x+w+4608,5420)):
    occupied[gx,gy]=(n,m)
def at(x,y):return struct.unpack_from('<H',raw,2*(y*8192+x))[0]
floor={x:next((y for y in range(289,330) if at(x,y)),None) for x in range(5290,5420)}
assert floor[5312]==298 and floor[5335]==319
rows={}
def put(x,y,m):
 if 5290<=x<5420 and 248<=y<315 and not at(x,y) and occupied.get((x,y),('background',-1))[0]=='background' and occupied.get((x,y),('background',-1))[1]!=m: rows[x,y]=m
# Rear-layer conduit follows the supporting canopy, not the walkable deck.
for cx in (5327,5359,5406):
 root=next((y for y in range(289,261,-1) if (cx,y) in occupied),None)
 assert root is not None,cx
 for y in range(root+1,299):
  for dx in (-1,0,1):put(cx+dx,y,65 if dx!=0 else 64)
 for x in range(cx-4,cx+5):
  for y in range(296,302):put(x,y,69 if y==299 and abs(x-cx)<3 else 64)
for x in range(5326,5408):
 for y in range(296,299):put(x,y,69 if y==297 else 64)
for x in range(5317,5335):
 for y in range(279,284):put(x,y,64)
 if x%4<2:put(x,282,79)
if len(rows)!=489:
 raise ValueError(f'Expected 489 rear edits, found {len(rows)}')
p.mkdir(parents=True,exist_ok=False)
for (x,y),m in sorted(rows.items()):
 layers['background']['rectangles'].append([x-4608,y,1,1,m])
(p/'wide-room-band-candidate.json').write_text(json.dumps(band,separators=(',',':'))+'\n')
(p/'wide-east-rear-candidate.json').write_text(json.dumps(rear,separators=(',',':'))+'\n')
(p/'threshold-edit.json').write_text(json.dumps(dict(play_sha=digest,changes=len(rows),bounds=[min(x for x,y in rows),min(y for x,y in rows),max(x for x,y in rows),max(y for x,y in rows)],floor_samples={x:floor[x] for x in [5290,5306,5312,5335,5370,5415]},rear_only=True,exact_added=[[x,y,m] for (x,y),m in sorted(rows.items())]),indent=2))
print('Grade',floor[5312],floor[5335],'background guidance cells',len(rows))
