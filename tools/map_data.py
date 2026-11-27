"""Turns boundary files in assets/src/geo into the small SVG paths the map uses. Run: python tools/map_data.py
Sources: outline OpenStreetMap (uganda.json); districts and regions geoBoundaries UGA ADM2 (public domain) and ADM1 (ODbL);
lakes Natural Earth 1:50m (public domain)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GEO = os.path.join(ROOT, "assets", "src", "geo")
OUT = os.path.join(ROOT, "tools", "uganda-map.json")

def load(p):
    with open(p, encoding="utf8") as f:
        return json.load(f)

ring = load(os.path.join(ROOT, "tools", "uganda.json"))
W, E = min(p[0] for p in ring), max(p[0] for p in ring)
S, N = min(p[1] for p in ring), max(p[1] for p in ring)

def simplify(pts, tol):  # Douglas-Peucker, without recursion
    keep = {0, len(pts) - 1}
    todo = [(0, len(pts) - 1)]
    while todo:
        a, b = todo.pop()
        (x1, y1), (x2, y2) = pts[a][:2], pts[b][:2]
        dx, dy = x2 - x1, y2 - y1
        length = (dx * dx + dy * dy) ** .5
        best, at = 0, None
        for i in range(a + 1, b):
            x, y = pts[i][:2]
            d = abs(dy * (x - x1) - dx * (y - y1)) / length if length else ((x - x1) ** 2 + (y - y1) ** 2) ** .5
            if d > best:
                best, at = d, i
        if best > tol:
            keep.add(at)
            todo += [(a, at), (at, b)]
    return [pts[i] for i in sorted(keep)]

def path(rings, tol):
    out = []
    for r in rings:
        s = simplify(r, tol)
        if len(s) > 3:
            out.append("M" + "L".join(f"{(p[0] - W) * 100:.1f} {(N - p[1]) * 100:.1f}" for p in s) + "Z")
    return "".join(out)

def rings_of(file, near=False):
    rings = []
    for f in load(os.path.join(GEO, file))["features"]:
        g = f["geometry"]
        if not g:
            continue
        for poly in ([g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]):
            outer = poly[0]
            if near and not any(W <= p[0] <= E and S <= p[1] <= N for p in outer):
                continue
            rings.append(outer)
    return rings

data = {"w": round((E - W) * 100, 1), "h": round((N - S) * 100, 1), "bounds": [W, E, S, N],
        "outline": path([ring], 0), "districts": path(rings_of("adm2.geojson"), .012),
        "regions": path(rings_of("adm1.geojson"), .012), "water": path(rings_of("lakes.geojson", near=True), .008)}
with open(OUT, "w", encoding="utf8", newline="\n") as f:
    json.dump(data, f, separators=(",", ":"))
print({k: len(v) for k, v in data.items() if isinstance(v, str)})
