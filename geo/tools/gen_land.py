"""Genera land.blood: máscara de tierra de 0,25 grados (1440 x 720, 1 bit por celda).

Uso: python -P gen_land.py ne_50m_land.geojson ../land.blood [vista_previa.png]
Fuente: Natural Earth 1:50m land (dominio público).
Fila 0 = 90N..89.75N; columna 0 = 180W..179.75W; bit 7 = columna más al oeste.
"""
import json
import sys
from PIL import Image, ImageDraw

W, H, SS = 1440, 720, 8
# Fracción mínima de la celda: por debajo de 0,5 para que sobreviva la tierra estrecha.
MIN_COVER = 0.36
# Islas con aeropuerto que el 1:50m no trae o deja en menos de una celda.
FORCE = {
    "San Andres": (12.58, -81.71), "Providencia": (13.36, -81.36),
    "Aruba": (12.50, -70.01), "Curacao": (12.17, -68.96), "Curacao O": (12.30, -69.10),
    "Bonaire": (12.17, -68.28), "Sint Maarten": (18.04, -63.10),
}


def main():
    src, dst = sys.argv[1], sys.argv[2]
    polys = []
    for f in json.load(open(src, encoding="utf-8"))["features"]:
        g = f["geometry"]
        polys += [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]

    k = 4 * SS

    def px(ring):
        return [((p[0] + 180) * k, (90 - p[1]) * k) for p in ring]

    def area(ring):
        return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(ring, ring[1:]))) / 2

    # De mayor a menor: así una isla dentro de un hueco se pinta después del hueco.
    polys.sort(key=lambda p: -area(p[0]))
    big = Image.new("L", (W * SS, H * SS), 0)
    d = ImageDraw.Draw(big)
    for p in polys:
        d.polygon(px(p[0]), fill=255)
        for hole in p[1:]:
            d.polygon(px(hole), fill=0)
    cover = big.reduce(SS).load()
    land = [[cover[x, y] >= MIN_COVER * 255 for x in range(W)] for y in range(H)]

    # Una isla que no alcanzó ninguna celda conserva la más cubierta.
    rescued = 0
    for p in polys:
        xs = [(q[0] + 180) * 4 for q in p[0]]
        ys = [(90 - q[1]) * 4 for q in p[0]]
        cells = [(x, y) for y in range(int(min(ys)), min(H - 1, int(max(ys))) + 1)
                 for x in range(int(min(xs)), min(W - 1, int(max(xs))) + 1)]
        if len(cells) < 64 and not any(land[y][x] for x, y in cells):
            x, y = max(cells, key=lambda c: cover[c])
            land[y][x] = True
            rescued += 1
    for lat, lon in FORCE.values():
        land[int((90 - lat) * 4)][int((lon + 180) * 4)] = True

    raw = bytes(sum(land[y][x + b] << (7 - b) for b in range(8)) for y in range(H) for x in range(0, W, 8))
    assert len(raw) == W * H // 8
    body = "".join("\\x%02x" % b for b in raw)
    with open(dst, "w", encoding="utf-8", newline="\n") as o:
        o.write("// Generado por tools/gen_land.py a partir de Natural Earth 1:50m (dominio público). No editar.\n")
        o.write("namespace geo\n\n")
        o.write("/// Un bit por celda de 0,25 grados. Va en .rodata: se consulta sin decodificar nada.\n")
        o.write('priv const LAND: [u8; %d] = b"%s"\n' % (len(raw), body))
    if len(sys.argv) > 3:
        im = Image.new("L", (W, H))
        im.putdata([255 if v else 0 for r in land for v in r])
        im.save(sys.argv[3])
    print("polys", len(polys), "rescued", rescued, "land cells", sum(map(sum, land)))


main()
