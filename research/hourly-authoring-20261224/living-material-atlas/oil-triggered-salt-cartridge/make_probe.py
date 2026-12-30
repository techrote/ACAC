from pathlib import Path
from struct import pack,unpack_from
from hashlib import sha256
import json
d=Path(__file__).resolve().parent
p=bytearray((d/'OilTriggeredSalt.play').read_bytes())
for k in range(512*512):
 if unpack_from('<H',p,3*k)[0]==16: p[3*k:3*k+3]=pack('<HB',0,0)
# Exact downstream cartridge geometry, isolate it from the long upstream behavior.
for i in (0,2):
 for x in range(15+162*i+129,15+162*i+144):
  k=283*512+x;p[3*k:3*k+3]=pack('<HB',16,0)
f=d/'OilFloatLocalProbe.play';f.write_bytes(p)
print(sha256(p).hexdigest())
