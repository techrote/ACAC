from pathlib import Path
from struct import pack,unpack_from
from hashlib import sha256
d=Path(__file__).resolve().parent
p=bytearray((d/'BrineCorrosionCatchRefined.play').read_bytes())
for k in range(512*512):
 if unpack_from('<H',p,3*k)[0]==16: p[3*k:3*k+3]=pack('<HB',0,0)
# Separate local causal contact probe: Brine first and right, Water middle.
# Right keeps the same mesh but a solid floor directly above it blocks contact.
for i in (0,2):
 base=15+162*i
 for y in range(241,245):
  for x in range(base+132,base+146):
   k=y*512+x; p[3*k:3*k+3]=pack('<HB',24,0)
for x in range(15+162*2+131,15+162*2+147):
 k=245*512+x;p[3*k:3*k+3]=pack('<HB',28,0)
f=d/'BareMeshLocalProbe.play';f.write_bytes(p)
print(sha256(p).hexdigest())
