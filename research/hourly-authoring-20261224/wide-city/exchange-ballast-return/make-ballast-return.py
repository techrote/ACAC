"""Author the stepped Ballast Return as a scoped editable delta."""
from pathlib import Path
import hashlib,json,sys
p=Path(sys.argv[1] if len(sys.argv)>1 else '.')
edits=[]
def box(x,y,w,h,m):
 assert 1820<=x and x+w<=2055 and 148<=y<y+h<=349
 edits.append([x,y,w,h,m])
# Upper branch reuses gallery y=163. The west descent doglegs through
# a landing pocket, then rejoins lower Pump underneath the standing piers.
for r in [(1849,148,81,43),(1849,185,46,77),(1849,233,97,43),
          (1903,250,43,84),(1903,311,146,37)]:
 box(*r,0)
# Flame-brown lower catch and steel west shroud. Panel lengths keep the
# horizontal connectors clear and don't touch the road or sump below.
for r in [(1844,185,5,85,62),(1895,191,4,43,62),(1849,270,53,6,62),
          (1946,263,4,48,62),(1898,276,5,53,62),(1903,344,101,4,62),
          (1844,222,5,3,76),(1895,207,4,3,76),(1946,272,4,3,76),
          (1898,292,5,3,76),(1911,341,13,3,58),(1980,341,16,3,58)]:
 box(*r)
data=dict(schema=1,name='Exchange Ballast Return',parent_sha256=hashlib.sha256((p/'counterflow.json').read_bytes()).hexdigest(),
 edits=edits,pump_start=[2181,340],upper_junction=[1927,163],return_waypoints=[[1870,168],[1870,251],[1926,252],[1926,326],[2029,328],[2140,332],[2181,340]])
(p/'ballast-return.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf8')
