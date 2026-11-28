"""Extrae las recetas del Recetario Alto Golfo (texto plano) a recetas.json.

Uso:
  textutil -convert txt -stdout "Recetario.docx" > /tmp/recetario.txt
  python3 tools/extraer_recetas.py /tmp/recetario.txt tools/recetas.json

El JSON resultante es la fuente editable del sitio; build.py lo lee.
"""
import json
import re
import sys
import unicodedata

RECETAS = [
    ("Almejas al vapor", "para-compartir"),
    ("Dip de almeja", "para-compartir"),
    ("Almejas Rockefeller", "para-compartir"),
    ("Gyozas rellenas de almeja", "para-compartir"),
    ("Crema de almejas", "fuertes"),
    ("Pasta alle vongole", "fuertes"),
    ("Risotto con almejas y espárragos", "fuertes"),
    ("Clamtini rojo", "en-el-bar"),
    ("Clamtini verde", "en-el-bar"),
    ("Shot de almeja", "en-el-bar"),
]
SUBGRUPOS = {"Masa", "Relleno", "Salsa", "Cómo armar las gyozas"}


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def limpiar(s):
    return re.sub(r"\s+", " ", s.replace("→", "")).strip()


def main(src, dst):
    lines = [l.rstrip("\n") for l in open(src, encoding="utf-8")]
    titulos = [t for t, _ in RECETAS]
    # Posición de cada título (después del índice de "Secciones")
    # El índice "Secciones" termina con el encabezado "En el bar"; las recetas empiezan después
    inicio_cuerpo = next(i for i, l in enumerate(lines) if l.strip() == "En el bar") + 1
    pos = {}
    for i in range(inicio_cuerpo, len(lines)):
        t = lines[i].strip()
        if t in titulos and t not in pos:
            pos[t] = i
    fin_global = len(lines)
    salida = []
    orden = sorted(pos.items(), key=lambda kv: kv[1])
    for n, (titulo, i0) in enumerate(orden):
        i1 = orden[n + 1][1] if n + 1 < len(orden) else fin_global
        bloque = [l for l in lines[i0 + 1:i1]]
        r = {"titulo": titulo, "slug": slug(titulo), "seccion": dict(RECETAS)[titulo],
             "intro": "", "porciones": "", "tiempo": "", "ingredientes": [], "preparacion": [],
             "sugerencias": []}
        estado = "intro"
        grupo_ing = {"grupo": "", "items": []}
        grupo_prep = {"grupo": "", "pasos": []}
        for raw in bloque:
            l = limpiar(raw)
            if not l:
                continue
            if l == "En el Bar" or l.startswith("Si hablamos de almejas y coctelería"):
                break
            if l.startswith("Tiempo estimado"):
                r["tiempo"] = l.split(":", 1)[1].strip().rstrip(".")
                continue
            if l.startswith("Rinde") or l.startswith("Para compartir"):
                r["porciones"] = l.rstrip(".")
                continue
            if l.startswith("Ingredientes"):
                estado = "ing"
                continue
            if l.startswith("Preparación"):
                if grupo_ing["items"]:
                    r["ingredientes"].append(grupo_ing)
                estado = "prep"
                continue
            if l.startswith("Sugerencia"):
                r["sugerencias"].append(l.split(":", 1)[1].strip())
                continue
            bullet = raw.lstrip().startswith("•")
            if estado == "intro":
                r["intro"] = (r["intro"] + " " + l).strip()
            elif estado == "ing":
                if l in SUBGRUPOS:
                    if grupo_ing["items"]:
                        r["ingredientes"].append(grupo_ing)
                    grupo_ing = {"grupo": l, "items": []}
                else:
                    grupo_ing["items"].append(l.lstrip("• ").strip())
            elif estado == "prep":
                if not bullet and l.strip() in SUBGRUPOS:
                    if grupo_prep["pasos"]:
                        r["preparacion"].append(grupo_prep)
                    grupo_prep = {"grupo": l.strip(), "pasos": []}
                else:
                    grupo_prep["pasos"].append(l.lstrip("• ").strip())
        if grupo_prep["pasos"]:
            r["preparacion"].append(grupo_prep)
        if estado == "ing" and grupo_ing["items"]:
            r["ingredientes"].append(grupo_ing)
        salida.append(r)
    json.dump(salida, open(dst, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    for r in salida:
        print(f'{r["slug"]:34} {r["porciones"][:28]:28} {r["tiempo"]:22} '
              f'ing={sum(len(g["items"]) for g in r["ingredientes"])} '
              f'pasos={sum(len(g["pasos"]) for g in r["preparacion"])} sug={len(r["sugerencias"])} intro={len(r["intro"])}')


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
