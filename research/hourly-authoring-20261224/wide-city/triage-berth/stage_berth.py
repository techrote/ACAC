"""Stage rear-only Drifter berth markings on the existing Wide City deck.

usage: python stage_berth.py WIDE_PLAY_U16 STOCK_ROOM_BAND_JSON [--out CANDIDATE_JSON]
Without --out this is a read-only validation. The input canvas is never written.
"""
import argparse
import copy
import hashlib
import json
import struct
from pathlib import Path

EXTENT = (8192, 512)
PLAY_SHA256 = "9b2af2e11b021693c0608d18983bdecf73eeaf389b830bb108cb6dab8ee2727a"
TILE_X = 4608
WEST, EAST, FLOOR = 5560, 5608, 319


def assert_valid(ok, why):
    if not ok:
        raise ValueError(why)


def stage(play, stock):
    assert_valid(len(play) == EXTENT[0] * EXTENT[1] * 2, "Wrong material-plane extent.")
    assert_valid(hashlib.sha256(play).hexdigest() == PLAY_SHA256, "Not the pinned stock Play plane.")
    assert_valid(stock["extent"] == [2048, 512], "Not the existing room-band tile.")
    planes = {p["id"]: p for p in stock["planes"]}
    assert_valid(len(planes) == len(stock["planes"]) and "background" in planes, "Ambiguous rear plane.")

    def material_at(x, y):
        return struct.unpack_from("<H", play, (y * EXTENT[0] + x) * 2)[0]

    deck = {material_at(x, FLOOR) for x in range(WEST, EAST + 1)}
    assert_valid(deck == {50}, "The mounting deck changed.")
    assert_valid(all(material_at(x, y) == 0 for x in range(WEST, EAST + 1)
                     for y in range(287, FLOOR)), "Stock berth headroom is obstructed.")

    paint = {}
    def box(x0, y0, w, h, mat):
        for x in range(x0, x0 + w):
            for y in range(y0, y0 + h):
                paint[x, y] = mat

    # Two steel rear wall bollards, each mounted all the way to the deck.
    # Keep the middle open behind the pilot and vehicle.
    for xc in (5565, 5603):
        box(xc - 3, 316, 7, 3, 62)  # bottom shoe touches the existing deck
        box(xc - 1, 300, 3, 16, 63)
        box(xc, 301, 1, 14, 65)
        box(xc - 3, 298, 7, 3, 62)
        box(xc - 2, 299, 5, 1, 68)
        box(xc - 2, 317, 1, 1, 65)
        box(xc + 2, 317, 1, 1, 65)

    # A recessed berth line, broken at both ends, under the proven approach.
    for x0 in (5575, 5581, 5587, 5593):
        box(x0, 315, 3, 1, 65)
    assert_valid(all(WEST <= x <= EAST and 287 <= y < FLOOR and material_at(x, y) == 0
                     for x, y in paint), "Rear cue left its verified dry recess.")
    for xc in (5565, 5603):
        assert_valid(all((xc, y) in paint for y in range(298, FLOOR)),
                     "A mounting post does not connect to the deck.")

    for name, plane in planes.items():
        if name == "background":
            continue
        for x, y, w, h, _ in plane.get("rectangles", []):
            x += TILE_X
            if x > EAST or x + w <= WEST or y >= FLOOR or y + h <= 287:
                continue
            assert_valid(not any(x <= px < x + w and y <= py < y + h for px, py in paint),
                         f"Rear cue would overlap the {name} layer.")

    before = {}
    for x, y, w, h, mat in planes["background"]["rectangles"]:
        x += TILE_X
        for px in range(max(x, WEST), min(x + w, EAST + 1)):
            for py in range(max(y, 287), min(y + h, FLOOR)):
                before[px, py] = mat
    assert_valid(all(p in before for p in paint), "Rear mounting surface is not present.")

    rows = []
    for (x, y), mat in sorted(paint.items(), key=lambda p: (p[0][1], p[0][0])):
        if before[x, y] == mat:
            continue
        x -= TILE_X
        if rows and rows[-1][1] == y and rows[-1][0] + rows[-1][2] == x and rows[-1][4] == mat:
            rows[-1][2] += 1
        else:
            rows.append([x, y, 1, 1, mat])
    candidate = copy.deepcopy(stock)
    rear = next(p for p in candidate["planes"] if p["id"] == "background")
    rear["rectangles"].extend(rows)
    restored = copy.deepcopy(candidate)
    restores = next(p for p in restored["planes"] if p["id"] == "background")
    del restores["rectangles"][len(planes["background"]["rectangles"]):]
    assert_valid(restored == stock, "Rollback does not match stock.")
    return candidate, {
        "play_sha256": PLAY_SHA256, "world_extent": list(EXTENT),
        "recolored_rear_cells": sum(row[2] for row in rows), "rectangles": len(rows),
        "mount_x": [5565, 5603], "mount_floor_y": FLOOR,
        "safe_headroom_cells": 49 * 32, "verified_flat_deck_cells": 49,
        "foreground_edits": 0, "actor_edits": 0, "rollback_matches": True,
        "evidence": "static composition only; not rendered, playtested or installed",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("play", type=Path)
    parser.add_argument("room_band", type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    if args.out is not None:
        assert_valid(args.out.resolve() not in {args.play.resolve(), args.room_band.resolve()},
                     "Choose a separate candidate output.")
    candidate, receipt = stage(args.play.read_bytes(), json.loads(args.room_band.read_text("utf-8-sig")))
    if args.out is not None:
        with args.out.open("x", encoding="utf-8") as output:
            json.dump(candidate, output, separators=(",", ":"))
            output.write("\n")
    print(json.dumps(receipt, sort_keys=True))


if __name__ == "__main__":
    main()
