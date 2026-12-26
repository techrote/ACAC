from pathlib import Path
import hashlib,json,struct,sys
d=Path(sys.argv[1]); p=Path(sys.argv[2])
source=(d/'wide-play.u16').read_bytes()
sha=lambda v:hashlib.sha256(v).hexdigest()
assert sha(source)=='9b2af2e11b021693c0608d18983bdecf73eeaf389b830bb108cb6dab8ee2727a'
prior=json.loads((p/'deck.json').read_text(encoding='utf8'))
assert prior['variant_sha256']=='94c63b7b90da218c825ce5abccfe98f4e1b428b96ee7d1395490a7356cef7715'
b=bytearray(source)
def apply(rects):
 for x,y,w,h,m in rects:
  assert x>=0 and x+w<=8192 and y>=0 and y+h<=512
  for row in range(y,y+h):
   n=(row*8192+x)*2
   b[n:n+w*2]=struct.pack('<H',m)*w
apply(prior['rects']);assert sha(b)==prior['variant_sha256'];base=bytes(b)
r=[]
# Lower the eastern apron gradually into the foundry's tram intake. The two
# existing roof piers stay visible, while their lower crossbeam becomes a lintel.
for x in range(5535,5684):
 y=319+((x-5535)*35)//121 if x<5656 else 354
 r.append([x,319,1,y-319,0]) if y>319 else None
 r.append([x,y,1,5,62])
# Slot below the piers; leave substantial overhead structure and footing.
r.append([5650,319,19,5,58])
# Smooth the rejoin to the original foundry ascent, without covering its lip.
for x in range(5684,5724):
 y=354-((x-5684)*7)//39
 r.append([x,347,1,y-347,0]) if y>347 else None
 r.append([x,y,1,5,62])
# Seat the existing Drifter overhead on an actual sightline-visible berth.
r.extend([[5567,305,44,4,58],[5569,303,38,2,50]])
# A solid receiving landing with an open-footed observation recess; the
# tall trainer bay remains separate ahead. Trim is below the walking surface.
r.extend([[5980,323,70,4,62],[6001,327,8,8,58],[6033,327,8,8,58]])
apply(r)
added=sum(a!=v for a,v in zip(memoryview(base).cast('H'),memoryview(b).cast('H')))
o=dict(schema=1,extent=[8192,512],baseline_sha256=sha(source),prior_sha256=sha(base),variant_sha256=sha(b),edited_cells_since_deck=added,rects=prior['rects']+r,addition=r,staging={'acrobat_spawn':[5440,307],'drifter_bay':[5590,288]})
Path('intake.json').write_text(json.dumps(o,indent=2)+'\n',encoding='utf8',newline='\n')
print('INTAKE',added,o['variant_sha256'])
