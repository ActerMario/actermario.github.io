# Dibuja los iconos pixelados (12x12) de la web en img/iconos/. Uso: python _generar/iconos.py
import os, math
from PIL import Image, ImageDraw
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(RAIZ, "img", "iconos")
K = (27, 16, 48, 255)
W = (255, 255, 255, 255)
N = 12

def contorno(im):
    px = im.load()
    lleno = [[px[x, y][3] > 0 for x in range(N)] for y in range(N)]
    for y in range(N):
        for x in range(N):
            if lleno[y][x]:
                continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)):
                xx, yy = x + dx, y + dy
                if 0 <= xx < N and 0 <= yy < N and lleno[yy][xx]:
                    px[x, y] = K
                    break

def brillo(im, color_claro, color_oscuro):
    # luz arriba-izquierda y sombra abajo-derecha, como los sprites de Mario
    px = im.load()
    base = [[px[x, y] for x in range(N)] for y in range(N)]
    for y in range(N):
        for x in range(N):
            c = base[y][x]
            if c[3] == 0 or c == K:
                continue
            if y > 0 and base[y - 1][x] == K or x > 0 and base[y][x - 1] == K:
                px[x, y] = color_claro
            elif y < N - 1 and base[y + 1][x] == K or x < N - 1 and base[y][x + 1] == K:
                px[x, y] = color_oscuro

def nuevo():
    im = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)

def guardar(im, nombre):
    im.save(os.path.join(OUT, nombre + ".png"))

# Jugar: triángulo verde
im, d = nuevo()
d.polygon([(2, 1), (2, 10), (10, 6), (10, 5)], fill=(61, 220, 74, 255))
contorno(im); brillo(im, (150, 255, 140, 255), (20, 150, 50, 255)); guardar(im, "jugar")

# Descargar: flecha azul hacia abajo
im, d = nuevo()
d.rectangle([4, 1, 7, 5], fill=(42, 167, 255, 255))
d.polygon([(1, 5), (10, 5), (6, 10), (5, 10)], fill=(42, 167, 255, 255))
contorno(im); brillo(im, (150, 220, 255, 255), (20, 90, 200, 255)); guardar(im, "descargar")

# Información: moneda morada con una i
im, d = nuevo()
d.ellipse([1, 1, 10, 10], fill=(166, 76, 255, 255))
contorno(im); brillo(im, (215, 160, 255, 255), (110, 30, 190, 255))
for p in [(5, 3), (6, 3), (5, 5), (6, 5), (5, 6), (6, 6), (5, 7), (6, 7), (5, 8), (6, 8)]:
    im.putpixel(p, W)
guardar(im, "info")

# Estrella: Super Estrella amarilla con ojos, dibujada a mano para que no se corte
ESTRELLA = [
    ".....KK.....",
    "....KLLK....",
    "....KLYK....",
    "KKKKLYYYKKKK",
    "KLLLYYYYYYDK",
    ".KLYKYYKYDK.",
    "..KYKYYKDK..",
    "..KYYYYYDK..",
    ".KYYYDDYYDK.",
    ".KYYDKKDYDK.",
    "KYDDK..KDDDK",
    "KKKK....KKKK",
]
COL = {"K": K, "L": (255, 245, 150, 255), "Y": (255, 212, 0, 255), "D": (240, 150, 0, 255)}
im = Image.new("RGBA", (N, N), (0, 0, 0, 0))
for y, fila in enumerate(ESTRELLA):
    for x, c in enumerate(fila):
        if c in COL:
            im.putpixel((x, y), COL[c])
guardar(im, "estrella")

# Móvil: rosa con pantalla celeste
im, d = nuevo()
d.rectangle([3, 1, 8, 10], fill=(255, 79, 154, 255))
contorno(im); brillo(im, (255, 170, 210, 255), (200, 30, 110, 255))
d.rectangle([4, 2, 7, 7], fill=(127, 233, 255, 255))
im.putpixel((4, 2), W)
d.rectangle([5, 9, 6, 9], fill=W)
guardar(im, "movil")

# Zip: caja regalo naranja con lazo rojo
im, d = nuevo()
d.rectangle([2, 4, 9, 10], fill=(255, 162, 43, 255))
d.rectangle([1, 2, 10, 4], fill=(255, 122, 0, 255))
contorno(im); brillo(im, (255, 210, 120, 255), (210, 90, 0, 255))
d.rectangle([5, 2, 6, 10], fill=(229, 37, 33, 255))
guardar(im, "zip")

# Hoja de muestra
hoja = Image.new("RGBA", (6 * 14 * 8, 14 * 8), (255, 255, 255, 255))
for i, n in enumerate(["jugar", "descargar", "info", "estrella", "movil", "zip"]):
    ic = Image.open(os.path.join(OUT, n + ".png")).resize((N * 8, N * 8), Image.NEAREST)
    hoja.paste(ic, (i * 14 * 8 + 8, 8), ic)
hoja.save(os.path.join(os.environ.get("TEMP", "."), "iconos_muestra.png"))
print("ok")
