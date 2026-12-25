"""Recreate the west-inlet abutment layer without copying or editing Play."""
from argparse import ArgumentParser
from pathlib import Path
import hashlib
import json
import struct

PINS = {
    "wide-play.u16": "7b49c5f9e69ed6f0b0ba21f9405cdafe16f8428a69fd02634e59a052358ae71f",
    "wide-play.json": "55a8fab0160efc490e42f6fe2628aacad755ef08c633ef1991e6d72f5850140d",
    "wide-room-band.json": "1e4b0b515f6d2fb1c0805f1c08c857bf162f244154c8be84fc5baeeab0b81dc8",
    "wide-east-rear.json": "c846d301787ba5415c557a22f5d8f33dc49cbd2b75fc1f7d3c654002334aa8d2",
}

parser = ArgumentParser(description=__doc__)
parser.add_argument("inputs", type=Path)
parser.add_argument("output", type=Path)
parser.add_argument("--control", action="store_true", help="make the identical owner with no rectangles")
args = parser.parse_args()
inputs = {name: (args.inputs / name).read_bytes() for name in PINS}
for name, data in inputs.items():
    if hashlib.sha256(data).hexdigest() != PINS[name]:
        raise ValueError(f"Unverified input: {name}")
play = inputs["wide-play.u16"]
if len(play) != 8192 * 512 * 2:
    raise ValueError("Wrong Play extent")
doc = json.loads(inputs["wide-east-rear.json"].decode("utf-8-sig"))
if doc["extent"] != [512, 512]:
    raise ValueError("Wrong rear-owner extent")
for plane in doc["planes"]:
    plane["rectangles"] = []
back, = [plane for plane in doc["planes"] if plane["id"] == "background"]
back["opacity"] = 0.74
rows = []
footprint = set()
for y in range(334, 367):
    width = 39 if y < 339 else max(6, 39 - (y-339)*33//27)
    rows.extend([[4382-4096, y, width-2, 1, 49], [4382-4096+width-2, y, 2, 1, 58]])
    footprint.update((x,y) for x in range(4382,4382+width))
if len(footprint) != 837 or any(struct.unpack_from("<H", play, 2*(8192*y+x))[0] for x,y in footprint):
    raise ValueError("Abutment is not wholly behind empty Play")
if not args.control:
    back["rectangles"] = rows
args.output.mkdir(parents=True, exist_ok=False)
data = (json.dumps(doc, separators=(",", ":")) + "\r\n").encode("utf-8")
(args.output/"wide-west-rear.json").write_bytes(data)
print(hashlib.sha256(data).hexdigest())
