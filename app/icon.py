# Dibuja el icono de la app (app.ico). Uso: python icon.py
from PIL import Image, ImageDraw, ImageFilter
import os
N = 1024
bg = Image.new("RGBA", (N, N), (0, 0, 0, 0))
mask = Image.new("L", (N, N), 0)
ImageDraw.Draw(mask).rounded_rectangle((32, 32, N - 32, N - 32), 220, fill=255)
base = Image.new("RGBA", (N, N), (19, 17, 32, 255))
glow = Image.new("RGBA", (N, N), (0, 0, 0, 0))
ImageDraw.Draw(glow).ellipse((330, 60, 1050, 780), fill=(124, 92, 246, 190))
base.alpha_composite(glow.filter(ImageFilter.GaussianBlur(150)))
d = ImageDraw.Draw(base)
for y in range(110, N - 80, 92):
    for x in range(110, N - 80, 92):
        d.ellipse((x - 13, y - 13, x + 13, y + 13), fill=(150, 130, 255, 70))
a, k, b = (235, 790), (330, 330), (775, 265)
pts = [((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * k[0] + t * t * b[0], (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * k[1] + t * t * b[1]) for t in [i / 600 for i in range(601)]]
def stroke(draw, r, color):
    for x, y in pts:
        draw.ellipse((x - r, y - r, x + r, y + r), fill=color)
line = Image.new("RGBA", (N, N), (0, 0, 0, 0))
stroke(ImageDraw.Draw(line), 55, (139, 116, 255, 255))
base.alpha_composite(line.filter(ImageFilter.GaussianBlur(26)))
stroke(d, 30, (226, 219, 255, 255))
for (x, y), r in ((a, 92), (b, 104)):
    d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, 255))
    d.ellipse((x - r * .45, y - r * .45, x + r * .45, y + r * .45), fill=(109, 78, 240, 255))
bg.paste(base, (0, 0), mask)
bg.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.ico"), sizes=[(s, s) for s in (16, 20, 24, 32, 40, 48, 64, 128, 256)])
