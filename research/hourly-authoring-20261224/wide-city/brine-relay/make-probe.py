from pathlib import Path
from struct import pack
from hashlib import sha256
import sys
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
for arm in ('candidate','water','relay-broken'):
 out=bytearray(512*512*3)
 raw=(p/(('candidate' if arm=='water' else arm)+'.play')).read_bytes()
 for y in range(310,375):
  for x in range(1728,1798):
   i=(y*8192+x)*3;j=((y-310+50)*512+x-1728+20)*3
   out[j:j+3]=raw[i:i+3]
 # Direct-contact diagnostic, same native world coordinates each time.
 if arm!='water':
  for y in range(338,341):
   for x in range(1733,1739):
    j=((y-310+50)*512+x-1728+20)*3;out[j:j+3]=pack('<HB',24,0)
 f=p/('local-'+arm+'.play');f.write_bytes(out);print(arm,sha256(out).hexdigest())

