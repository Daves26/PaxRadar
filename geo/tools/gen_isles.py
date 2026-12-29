"""Genera isles.blood: un punto de tierra por cada isla pequeña de la máscara de land.blood.

Uso: python -P gen_isles.py ../land.blood ../isles.blood
Guarda, por isla, grados desde 180W y "grados de Mercator" hacia el norte (como `merc`).
"""
import math
import re
import sys

W, H = 1440, 720
# Celdas de 0,25 grados: una isla mayor enciende puntos por sí sola incluso con el mundo entero a la vista.
MAX_CELLS = 400
SOUTH = -60


def main():
    text = open(sys.argv[1], encoding="utf-8").read()
    raw = bytes(int(h, 16) for h in re.findall(r"\\x([0-9a-fA-F]{2})", text[text.index('b"'):]))
    assert len(raw) == W * H // 8, len(raw)
    land = [[raw[y * 180 + x // 8] >> (7 - x % 8) & 1 for x in range(W)] for y in range(H)]
    out = []
    for y in range(H):
        for x in range(W):
            if not land[y][x]:
                continue
            land[y][x] = 0
            cells, k = [(x, y)], 0
            while k < len(cells):
                cx, cy = cells[k]
                k += 1
                for dy in (-1, 0, 1):
                    for dx in (-1, 0, 1):
                        # La columna no se normaliza en la lista: una isla sobre el antimeridiano tiene un solo centro.
                        nx, ny = cx + dx, cy + dy
                        if 0 <= ny < H and land[ny][nx % W]:
                            land[ny][nx % W] = 0
                            cells.append((nx, ny))
            if len(cells) > MAX_CELLS:
                continue
            mx = sum(c[0] for c in cells) / len(cells)
            my = sum(c[1] for c in cells) / len(cells)
            ix, iy = min(cells, key=lambda c: (c[0] - mx) ** 2 + (c[1] - my) ** 2)
            lat = 90 - (iy + 0.5) / 4
            if SOUTH < lat < 85:
                merc = math.degrees(math.log(math.tan(math.radians(lat) / 2 + math.pi / 4)))
                out.append((ix % W / 4 + 0.125, merc))
    rows = [", ".join(f"{a:.3f}, {b:.3f}" for a, b in out[i:i + 8]) for i in range(0, len(out), 8)]
    with open(sys.argv[2], "w", encoding="utf-8", newline="\n") as f:
        f.write("// Generado por tools/gen_isles.py a partir de land.blood. No editar.\nnamespace geo\n\n")
        f.write(f"priv const ISLE_COUNT: u64 = {len(out)}\n")
        f.write("/// Por isla: grados al este de 180W y grados de Mercator al norte del ecuador.\n")
        f.write(f"priv const ISLES: [f32; {len(out) * 2}] = [\n    " + "\n    ".join(rows) + "\n]\n")
    print(len(out), "islas")


main()
