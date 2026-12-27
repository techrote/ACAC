"""Generate two matched roof section boards; no external input files."""
from pathlib import Path
from struct import pack
import hashlib, json, sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
root.mkdir(parents=True, exist_ok=True)
cases = []
for material, label in [(46, 'OakEaves'), (47, 'ThatchEaves')]:
    plane = bytearray(512 * 512 * 2)
    def rect(x, y, w, h, material):
        assert 0 <= x < x+w <= 512 and 0 <= y < y+h <= 512
        for row in range(y, y+h):
            i = (row*512+x)*2
            plane[i:i+2*w] = pack('<H', material)*w

    for wall in [(0,0,512,1),(0,511,512,1),(0,0,1,512),(511,0,1,512)]:
        rect(*wall, 1)
    for i in range(4):
        x = 12 + 122*i
        # Matched nonflammable work area, wet-side catch tray and undercut eave.
        rect(x,180,118,3,28); rect(x,324,118,4,28)
        rect(x,180,3,148,28); rect(x+115,180,3,148,28)
        rect(x+8,308,103,8,28)
        rect(x+12,284,52,6,28)
        rect(x+12,275,48,9,16)
        rect(x+12,235,84,12,material)
        rect(x+84,247,12,26,material)
        rect(x+16,247,10,13,material)
        # Starter meets the underside and the adjacent wick down to the fuel.
        if i != 3:
            rect(x+13,260,34,15,6)
        if i == 1:
            # A complete noncombustible separation including the roof section.
            rect(x+54,183,8,125,28)
        if i == 2:
            # A deep prefill surrounds rather than replaces the starter and fuel.
            # Leave every cell of the solid work and starter identical to dry.
            for row in range(247,308):
                for col in range(x+3,x+115):
                    at=(row*512+col)*2
                    if plane[at:at+2] == b'\x00\x00':
                        plane[at:at+2]=pack('<H',3)
    (root / (label + '.u16')).write_bytes(plane)
    cases.append(dict(label=label, file=label+'.u16', material=material,
                      reference_count= (84*12+12*26+10*13)*4-8*12,
                      count_water=sum(plane[k:k+2]==b'\x03\x00' for k in range(0,len(plane),2)), sha256=hashlib.sha256(plane).hexdigest()))
(root/'suite.json').write_text(json.dumps(cases, indent=2)+'\n', encoding='utf-8')
