"""Imprime la caja de contenido (x y w h) de un PNG RGBA ignorando transparencia y blanco."""
import sys, zlib, struct
d = open(sys.argv[1], 'rb').read(); p = 8; idat = b''
while p < len(d):
    n, = struct.unpack('>I', d[p:p+4]); t = d[p+4:p+8]; c = d[p+8:p+8+n]
    if t == b'IHDR': w, h, bd, ct = struct.unpack('>IIBB', c[:10])
    if t == b'IDAT': idat += c
    p += 12 + n
raw = zlib.decompress(idat); bpp = {6: 4, 2: 3}[ct]; st = w * bpp; prev = bytearray(st); i = 0
x0, y0, x1, y1 = w, h, -1, -1
for y in range(h):
    f = raw[i]; i += 1; line = bytearray(raw[i:i+st]); i += st
    for x in range(st):
        a = line[x-bpp] if x >= bpp else 0; b = prev[x]; c = prev[x-bpp] if x >= bpp else 0
        if f == 1: line[x] = (line[x] + a) & 255
        elif f == 2: line[x] = (line[x] + b) & 255
        elif f == 3: line[x] = (line[x] + (a + b) // 2) & 255
        elif f == 4:
            pp = a + b - c; pa, pb, pc = abs(pp-a), abs(pp-b), abs(pp-c)
            line[x] = (line[x] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
    prev = line
    for x in range(w):
        px = line[x*bpp:x*bpp+bpp]
        if (bpp == 4 and px[3] < 20): continue
        if sys.argv[2:] == ['blanco'] or min(px[:3]) < 235:
            if x < x0: x0 = x
            if x > x1: x1 = x
            if y < y0: y0 = y
            if y > y1: y1 = y
print(w, h, x0, y0, x1 - x0 + 1, y1 - y0 + 1)
