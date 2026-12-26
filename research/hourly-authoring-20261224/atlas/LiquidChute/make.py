from pathlib import Path
import hashlib, json, struct, sys

root = Path(sys.argv[1])
root.mkdir(parents=True, exist_ok=True)
rows = []
planes = []
for label, mid in [('MercuryChute', 33), ('WaterChute', 3), ('StoneChute', 13), ('WallChute', 1)]:
    raw = bytearray(512 * 512 * 2)
    def rect(x, y, w, h, material):
        for row in range(y, y + h):
            start = 2 * (row * 512 + x)
            raw[start:start+2*w] = struct.pack('<H', material) * w
    rect(43, 28, 68, 78, 1)
    rect(47, 32, 60, 70, 0)
    rect(47, 59, 25, 4, 1)
    rect(83, 59, 24, 4, 1)
    rect(52, 42, 48, 8, mid)
    name = label + '.u16'
    (root / name).write_bytes(raw)
    planes.append(memoryview(raw).cast('H'))
    rows.append(dict(label=label, file=name, material=mid, sha256=hashlib.sha256(raw).hexdigest()))
assert all(sum(a != b for a, b in zip(planes[0], other, strict=True)) == 384 for other in planes[1:])
(root / 'suite.json').write_text(json.dumps(rows, indent=2) + '\n', encoding='utf-8')
