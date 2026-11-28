# altogolfo.com

Sitio estático de Alto Golfo Seafoods, publicado con GitHub Pages.

## Editar contenido

| Qué | Dónde |
|---|---|
| Recetas (ingredientes, pasos, sugerencias, maridajes) | `tools/recetas.json` |
| Productos y fichas técnicas, servicios, WhatsApp, redes | diccionarios al inicio de `tools/build.py` |
| Textos de inicio, historia, recetario | funciones `inicio()`, `historia()`, `recetario()` en `tools/build.py` |
| Relato "Un diminuto tsunami" | `tools/contenido/un-diminuto-tsunami.html` |
| Estilos | `assets/css/site.css` |

Después de editar, regenera las páginas:

```bash
python3 tools/build.py
```

Para verlo en local:

```bash
python3 -m http.server 8040
```

y abre http://localhost:8040

## Imágenes y video

`tools/optimizar_imagenes.sh` genera `assets/img/` (dos tamaños por foto) desde la carpeta de Drive `Alto Golfo/` y las fotos rescatadas de Squarespace (`img/`, fuera del repo). El fondo del inicio es `assets/video/mar.mp4` (Dron 11, 14 s, sin audio): la página muestra primero un cuadro del video y el video entra cuando terminó de cargar. No se descarga en celular, con ahorro de datos ni con "reducir movimiento".

## Identidad

Tipografías del manual: RomelioSans (títulos), Baginda Script (acento), Avenir (texto), Bodoni 72 (secundaria). RomelioSans no trae á é ó ú ñ; esas letras se ven en Optima o Tenor Sans. Avenir no se incrusta: se ve en dispositivos Apple; en los demás, Figtree.

## URLs anteriores

Las rutas del sitio de Squarespace (`/nuestrahistoria`, `/blog/risotto`, `/contact-1`, etc.) redirigen a las nuevas.
