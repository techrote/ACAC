import hashlib,json,pathlib
p=pathlib.Path(".")
read=lambda s:json.loads((p/s).read_text(encoding="utf-8-sig"))
edits=[
 # Air volumes: two right-side mouths, a roomy left settling bay,
 # and a dogleg reopening into the existing lower ballast throat.
 [1772,231,65,94,0],[1812,235,58,37,0],[1808,284,128,42,0],
 # Outer steel enclosure and bottom rail, above the protected lower roads.
 [1767,222,5,104,62],[1767,222,76,5,62],[1767,321,39,5,62],
 [1772,228,29,3,58],[1772,316,30,3,58],[1803,262,5,22,62],
 [1803,262,6,3,53],[1803,281,6,3,53],
 [1838,271,42,4,62],[1837,282,50,3,62],
 [1784,232,13,3,76],[1824,237,9,3,76],[1803,265,5,3,76],
 [1833,318,12,3,58],[1861,318,12,3,58],[1891,318,12,3,58],
]
def cells(rows):
 return {(x,y) for x0,y0,w,h,_ in rows for x in range(x0,x0+w) for y in range(y0,y0+h)}
protected=cells(read("bypass.json")["edits"]+read("drain.json")["edits"])
assert not cells(edits)&protected
parent=hashlib.sha256((p/"ballast-return.json").read_bytes()).hexdigest()
data=dict(schema=1,name="Exchange Equalizer Bypass",parent_sha256=parent,protected_road_and_drain_cells=len(protected),edits=edits,return_waypoints=[[1870,168],[1870,251],[1830,250],[1787,250],[1787,301],[1835,303],[1925,302],[1926,325],[2029,328],[2140,332],[2181,340]])
(p/"equalizer.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
