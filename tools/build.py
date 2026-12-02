"""Genera el sitio estático de Alto Golfo Seafoods.

Uso:  python3 tools/build.py
Escribe los .html en la raíz de website/. Todas las rutas son relativas, así que el
sitio funciona igual en GitHub Pages (usuario.github.io/repo/) que con dominio propio.
Contenido editable: tools/recetas.json (recetas), tools/contenido/*.html (artículos)
y los diccionarios de este archivo (productos, servicios).
"""
import html
import json
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(RAIZ, "tools")
SITIO = "https://www.altogolfo.com"

WA_NUM = "526462586705"
WA_TXT = "Hola%2C%20vengo%20del%20sitio%20web%20y%20quiero%20hacer%20un%20pedido"
WA = f"https://wa.me/{WA_NUM}?text={WA_TXT}"
EMAIL = "ventas@altogolfo.com"
REDES = {
    "Instagram": "https://www.instagram.com/altogolfo/",
    "Facebook": "https://www.facebook.com/Alto-Golfo-110774958078917",
    "LinkedIn": "https://www.linkedin.com/company/81886580/",
    "YouTube": "https://www.youtube.com/channel/UCLdGB0IU2EB_NWekuLX1HQQ",
}
SECCIONES = {"para-compartir": "Para compartir", "fuertes": "Fuertes", "en-el-bar": "En el bar"}

e = html.escape


def version(rel):
    """Huella corta del archivo para que el navegador baje la versión nueva tras cada cambio."""
    import hashlib
    with open(os.path.join(RAIZ, rel), "rb") as f:
        return hashlib.md5(f.read()).hexdigest()[:8]

# ---------- íconos ----------
I_WA = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 11.5a8.4 8.4 0 0 1-12.4 7.4L3 21l2.1-5.4A8.4 8.4 0 1 1 21 11.5z"/></svg>'
I_FLECHA = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
I_ATRAS = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 18l-6-6 6-6"/></svg>'
I_SIG = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 18l6-6-6-6"/></svg>'
I_MAIL = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>'
I_RED = {
    "Instagram": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1"/></svg>',
    "Facebook": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M15 3h-2.5A3.5 3.5 0 0 0 9 6.5V21M6 10h8"/></svg>',
    "LinkedIn": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 10v8M6 6v.01M10 18v-8M10 13a3 3 0 0 1 6 0v5"/></svg>',
    "YouTube": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="5" width="20" height="14" rx="4"/><path d="m10 9 5 3-5 3z"/></svg>',
}
I_MENU = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'

# ---------- productos (Fichas técnicas Alto Golfo, actualizado 16/06/2022) ----------
PRODUCTOS = [
    {"id": "almeja-chione", "nombre": "Almeja Chione", "kicker": "Nuestro producto principal", "sci": "Chione spp.",
     "img": "chione-costal", "pie": "Almeja Chione, también llamada arenera o arrocera.",
     "desc": "Concha color blanco con crestas radiales color café a grisáceo. Disponible todo el año. Depurada en almacenamiento húmedo refrigerado, libre de arena. Certificada por Cofepris.",
     "talla": "4–7 cm", "vida": "6 días o más", "tarjeta": "Silvestre · Alto Golfo · 4–7 cm",
     "filas": [("Nombre común", "Almeja arenera o arrocera"),
               ("Origen", "Reserva de la Biosfera del Alto Golfo de California"),
               ("Producción", "Recolección manual"),
               ("Presentación", "Viva, fresca, empaque en malla. También carne de almeja empacada al vacío y caldo de almeja en frasco de vidrio al vacío."),
               ("Manejo", "Mantener en refrigeración de 2 a 7 °C. No sumergir en agua ni hielo. No cerrar en bolsa o recipiente hermético: el producto está vivo y debe poder respirar. Cubrir con un trapo húmedo para conservar humedad y atrapar el agua que sueltan. Enjuagar cada dos días y retirar las almejas que permanezcan abiertas. Con estos cuidados su vida de anaquel puede extenderse hasta 12 días.")]},
    {"id": "ostion-japones", "nombre": "Ostión japonés", "kicker": "Acuacultura", "sci": "Crassostrea gigas",
     "img": "ostion", "pie": "Ostión del Pacífico, japonés o gigas.",
     "desc": "Ostión estético con buen rendimiento de carne en relación con el tamaño de la concha. El sabor del ostión del Pacífico es más cremoso y de menor salinidad.",
     "talla": "6–8 cm", "vida": "Hasta 7 días", "tarjeta": "Acuacultura · San Quintín · 6–8 cm",
     "filas": [("Nombre común", "Ostión japonés o Baja"),
               ("Origen", "Bahía de San Quintín, Baja California"),
               ("Producción", "Acuacultura. Larva criada en canasta australiana; la rotación mediante mareas le da una buena forma."),
               ("Presentación", "Vivo, fresco, empaque en malla"),
               ("Manejo", "Mantener en refrigeración de 2 a 7 °C. No sumergir en agua ni hielo. No cerrar en bolsa o recipiente hermético: el producto está vivo y debe poder respirar.")]},
    {"id": "mejillon-mediterraneo", "nombre": "Mejillón mediterráneo", "kicker": "Acuacultura", "sci": "Mytilus galloprovincialis",
     "img": "mejillon", "pie": "Mejillón mediterráneo o de Galicia.",
     "desc": "Cultivado en long-line en el Océano Pacífico, en Rincón de Ballenas, Ensenada: un entorno ideal y natural para los mejillones. El resultado es un mejillón regordete, con buen relleno de carne y un suculento sabor.",
     "talla": "5–7 cm", "vida": "5 a 7 días", "tarjeta": "Long-line · Rincón de Ballenas · 5–7 cm",
     "filas": [("Nombre común", "Mejillón mediterráneo o de Galicia"),
               ("Origen", "Rincón de Ballenas, Ensenada, Baja California. Litoral del Pacífico."),
               ("Producción", "Acuacultura por sistema long-line"),
               ("Presentación", "Vivo, fresco, empaque en malla. Aprox. 50 piezas por kg."),
               ("Manejo", "No colocar en recipiente hermético ni en agua. Mantener en refrigeración si es para consumo inmediato. Para más de dos días, almacenar en la malla sobre hielo, idealmente apretado y en una bolsa que le permita respirar.")]},
    {"id": "almeja-reina", "nombre": "Almeja reina", "kicker": "Otras almejas", "sci": "",
     "img": "reina", "pie": "Almeja reina o blanca.", "desc": "También conocida como almeja blanca.",
     "tarjeta": "También llamada almeja blanca", "filas": []},
    {"id": "pata-de-mula", "nombre": "Pata de mula", "kicker": "Otras almejas", "sci": "",
     "img": "pata-de-mula", "pie": "Almeja pata de mula roja.", "desc": "Disponible en variedades roja y negra.",
     "tarjeta": "Roja y negra", "filas": []},
]

SERVICIOS = [
    ("mayoreo", "Mayoreo", "Proveemos almeja Chione viva al mayoreo vía terrestre, entregada en unidades refrigeradas dentro de Baja California y regiones circundantes."),
    ("restaurantes", "Restaurantes", "Entregamos a restaurantes y pescaderías de Baja California todos los días, gracias a nuestros socios logísticos y distribuidores. En Ensenada el producto puede recolectarse directamente."),
    ("catering", "Catering", "Servicio personalizado para caterings y eventos, con entrega gratuita en Ensenada y Valle de Guadalupe."),
    ("envios", "Envíos nacionales", "Envíos aéreos en hieleras con capacidad de 20 kg. Solicita tu cotización."),
]


# ---------- utilidades ----------
def pic(prefijo, nombre, alt, sizes="100vw", lazy=True, cls=""):
    carga = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="{prefijo}assets/img/{nombre}.jpg" srcset="{prefijo}assets/img/{nombre}-800.jpg 800w, '
            f'{prefijo}assets/img/{nombre}.jpg 1600w" sizes="{sizes}" alt="{e(alt)}"{carga}>')


def nav(p, actual):
    items = [("productos/", "Productos", "productos"), ("#servicios" if actual == "inicio" else "index.html#servicios", "Servicios", ""),
             ("#origen" if actual == "inicio" else "index.html#origen", "Origen", ""),
             ("historia/", "Nuestra historia", "historia"), ("recetario/", "Recetario", "recetario")]
    links = []
    for href, txt, key in items:
        h = href if href.startswith("#") else p + href
        cur = ' aria-current="page"' if key and key == actual else ""
        links.append(f'<a href="{h}"{cur}>{txt}</a>')
    return f'''<a class="skip" href="#contenido">Saltar al contenido</a>
<nav class="nav" aria-label="Principal">
  <div class="wrap nav-in">
    <a class="nav-logo" href="{p}index.html" aria-label="Alto Golfo Seafoods, inicio"><img src="{p}assets/img/logo-color.png" alt="Alto Golfo Seafoods" width="174" height="46"></a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="menu" aria-label="Abrir menú">{I_MENU}</button>
    <div class="nav-links" id="menu">
      {"".join(links)}
      <a class="btn btn-oro" href="{WA}" target="_blank" rel="noopener">{I_WA} Pedir</a>
    </div>
  </div>
</nav>'''


def pie(p):
    redes = "".join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{n}">{I_RED[n]}</a>' for n, u in REDES.items())
    return f'''<footer class="pie-sitio" id="contacto">
  <img class="ola" src="{p}assets/img/grafico-ola.png" alt="" loading="lazy">
  <div class="wrap pie-in">
    <div style="flex:1 1 520px">
      <h2 class="h1" style="font-size:clamp(44px,5vw,76px)">Contáctanos</h2>
      <p class="script" style="margin-bottom:32px">hacemos tu pedido</p>
      <div style="display:flex;flex-wrap:wrap;gap:12px">
        <a class="btn btn-oro" href="{WA}" target="_blank" rel="noopener">{I_WA} WhatsApp (646) 258-6705</a>
        <a class="btn btn-vidrio" href="mailto:{EMAIL}">{I_MAIL} {EMAIL}</a>
      </div>
    </div>
    <div style="display:flex;flex-direction:column;gap:16px;align-items:flex-start">
      <img class="pie-logo" src="{p}assets/img/logo-blanco.png" alt="Alto Golfo Seafoods" width="240" height="63" loading="lazy">
      <p style="margin:0;color:#C4CEE6">Ensenada, Baja California, México</p>
      <div class="redes">{redes}</div>
    </div>
  </div>
  <div class="wrap pie-legal"><span>© Alto Golfo Seafoods</span><span>Empresa familiar desde 1987</span></div>
</footer>'''


def pagina(ruta, titulo, desc, cuerpo, actual="", og_img="og.jpg", extra_head=""):
    depth = ruta.count("/") - (0 if ruta.endswith(".html") else 0)
    depth = len([x for x in ruta.split("/")[:-1] if x])
    p = "../" * depth
    url = SITIO + "/" + (ruta[:-10] if ruta.endswith("index.html") else ruta)
    doc = f'''<!doctype html>
<html lang="es-MX">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Alto Golfo Seafoods">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITIO}/assets/img/{og_img}">
<meta property="og:locale" content="es_MX">
<meta name="theme-color" content="#001B5B">
<link rel="icon" type="image/png" href="{p}assets/img/favicon-512.png">
<link rel="apple-touch-icon" href="{p}assets/img/apple-touch-icon.png">
<link rel="preload" href="{p}assets/fonts/romelio-sans.otf" as="font" type="font/otf" crossorigin>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&family=Tenor+Sans&display=swap">
<link rel="stylesheet" href="{p}assets/css/site.css?v={version('assets/css/site.css')}">
{extra_head}
</head>
<body>
{nav(p, actual)}
<main id="contenido">
{cuerpo(p)}
</main>
{pie(p)}
<script src="{p}assets/js/site.js?v={version('assets/js/site.js')}" defer></script>
</body>
</html>
'''
    destino = os.path.join(RAIZ, ruta)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w", encoding="utf-8") as f:
        f.write(doc)
    return ruta


def redireccion(ruta, destino_rel):
    depth = len([x for x in ruta.split("/")[:-1] if x])
    p = "../" * depth
    to = p + destino_rel
    doc = f'''<!doctype html>
<html lang="es-MX"><head><meta charset="utf-8"><title>Alto Golfo Seafoods</title>
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={to}">
<link rel="canonical" href="{SITIO}/{destino_rel.replace("index.html", "")}">
<script>location.replace("{to}" + location.hash)</script></head>
<body><p>Esta página se mudó: <a href="{to}">continuar</a>.</p></body></html>
'''
    destino = os.path.join(RAIZ, ruta)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w", encoding="utf-8") as f:
        f.write(doc)


# ---------- páginas ----------
def inicio(recetas):
    def cuerpo(p):
        tarjetas = "".join(f'''
    <a class="tarjeta" href="{p}productos/#{x["id"]}">
      <div class="foto">{pic(p, x["img"], x["nombre"], "340px")}</div>
      <div class="txt"><p class="t">{x["nombre"]}</p><p class="s">{x["tarjeta"]}</p></div>
    </a>''' for x in PRODUCTOS)
        servicios = "".join(f'''
      <div class="servicio revelar">
        <img src="{p}assets/img/icono-{k}.svg" alt="" width="64" height="64" loading="lazy">
        <h3 class="h3">{t}</h3>
        <p>{d}</p>
      </div>''' for k, t, d in SERVICIOS)
        r = {x["slug"]: x for x in recetas}

        def mosaico(slug, cls):
            x = r[slug]
            return f'''<a class="{cls}" href="{p}recetario/{slug}/"><div class="foto">{pic(p, slug, x["titulo"], "(max-width: 900px) 100vw, 50vw")}</div>
        <div class="pie"><p class="k">{SECCIONES[x["seccion"]]} · {x["tiempo"]}</p><p class="t">{x["titulo"]}</p></div></a>'''
        return f'''
<header class="hero">
  {pic(p, "hero", "Panga al atardecer en el Alto Golfo de California", "100vw", lazy=False, cls="hero-media kb")}
  <video class="hero-media" data-src="{p}assets/video/mar.mp4" muted loop playsinline preload="none" aria-hidden="true"></video>
  <div class="hero-sombra"></div>
  <div class="wrap hero-in">
    <div style="max-width:900px">
      <p class="eyebrow rise">Empresa familiar desde 1987</p>
      <h1 class="h1 rise d1">Principal proveedor de almeja Chione en México</h1>
      <p class="script rise d2" style="margin-top:6px">una probadita del mar</p>
      <div class="hero-acciones rise d3">
        <a class="btn btn-oro" href="{WA}" target="_blank" rel="noopener">{I_WA} Pedidos por WhatsApp</a>
        <a class="btn btn-blanco" href="{p}productos/">Ver productos {I_FLECHA}</a>
      </div>
    </div>
    <button class="hero-pausa" type="button" aria-label="Pausar video de fondo"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6" y="5" width="4" height="14" rx="1"/><rect x="14" y="5" width="4" height="14" rx="1"/></svg></button>
  </div>
  <div class="credenciales">
    <ul class="wrap"><li>Certificación Cofepris</li><li>Miembros del Programa Mexicano de Sanidad de Moluscos Bivalvos</li><li>Pesca silvestre de bajo impacto ecológico</li></ul>
  </div>
</header>

<section class="wrap sec grid12" aria-labelledby="chione" style="align-items:center">
  <div class="chione-foto foto revelar">{pic(p, "chione-costal", "Costal de almejas Chione frescas", "(max-width: 900px) 100vw, 58vw")}</div>
  <div class="chione-txt revelar">
    <p class="eyebrow">Nuestro producto</p>
    <h2 class="h2" id="chione">La almeja Chione</h2>
    <hr class="rule">
    <p class="lead">Tiene una concha color blanco con crestas radiales color café a grisáceo. Es pequeña en comparación con otras especies: las más grandes llegan a medir 10 cm de largo. Esta variedad puede encontrarse de manera abundante en el Golfo de California.</p>
    <p class="lead solo-escritorio" style="margin-bottom:28px">Pertenecemos al Programa Mexicano de Sanidad de Moluscos Bivalvos (PMSMB) y contamos con certificación de calidad sanitaria de agua y producto otorgada por Cofepris.</p>
    <a class="btn btn-azul" href="{p}productos/#almeja-chione">Ver ficha técnica {I_FLECHA}</a>
  </div>
</section>

<section class="origen" id="origen" aria-labelledby="h-origen">
  <div class="wrap sec grid12" style="align-items:center">
    <div class="origen-txt revelar">
      <p class="eyebrow">Procedencia</p>
      <h2 class="h2" id="h-origen">Del Alto Golfo de California</h2>
      <hr class="rule">
      <p class="lead">Los sitios de cosecha están dentro de la Reserva de la Biosfera del Alto Golfo; la captura de almejas está permitida en esta zona, pues tiene un bajo impacto ecológico. Trabajamos con dos comunidades costeras:</p>
      <ul class="lugares">
        <li><span><strong>San Felipe</strong><small>Baja California</small></span></li>
        <li><span><strong>Golfo de Santa Clara</strong><small>Sonora</small></span></li>
      </ul>
    </div>
    <div class="origen-mapa">
      <div class="mapa">
        <img src="{p}assets/img/mapa.png" alt="Mapa de la Reserva de la Biosfera del Alto Golfo de California con San Felipe y Golfo de Santa Clara" loading="lazy">
        <div class="pin p1 izq" style="left:32.7%;top:46.3%"><i></i><b></b><span>San Felipe</span></div>
        <div class="pin p2 der" style="left:71.3%;top:36%"><i></i><b></b><span>Golfo de Santa Clara</span></div>
      </div>
    </div>
  </div>
</section>

<section style="padding:24px clamp(12px,2vw,24px) 0" aria-labelledby="cosecha">
  <div class="banda">
    {pic(p, "cosecha", "Almejero recolectando almejas en la arena durante la marea baja", "100vw")}
    <div class="banda-in">
      <div style="flex:1 1 480px">
        <p class="eyebrow">El proceso</p>
        <h2 class="h1" id="cosecha" style="font-size:clamp(44px,5vw,76px)">Una por una, a mano</h2>
      </div>
      <p class="lead">Nuestras almejas son silvestres: durante las mareas bajas caminamos en la arena y las cosechamos a mano, una por una.</p>
    </div>
  </div>
</section>

<section class="wrap sec" aria-labelledby="video" style="padding-bottom:40px">
  <div class="grid12" style="align-items:center">
    <div style="grid-column:span 7" class="revelar">
      <div class="yt-caja"><button class="yt" type="button" data-id="Mea4YtpMPPA" data-title="¿De dónde vienen las almejas?">
        <img src="{p}assets/img/video-almejas.jpg" alt="" loading="lazy">
        <span><i><svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5l12 7-12 7z"/></svg></i>Ver video</span>
      </button></div>
    </div>
    <div style="grid-column:9 / span 4" class="revelar">
      <p class="eyebrow">Video</p>
      <h2 class="h2" id="video">¿De dónde vienen las almejas?</h2>
      <hr class="rule">
      <p class="lead">Acompáñanos al Alto Golfo a conocer cómo se cosecha la almeja Chione.</p>
    </div>
  </div>
</section>

<section class="productos-sec" aria-labelledby="otros">
  <div class="wrap sec-head">
    <div><p class="eyebrow">Productos</p><h2 class="h2" id="otros">Vivos, frescos y depurados</h2></div>
    <div class="flechas">
      <button class="flecha" type="button" data-rail="rail-productos" data-dir="prev" aria-label="Anterior">{I_ATRAS}</button>
      <button class="flecha llena" type="button" data-rail="rail-productos" data-dir="next" aria-label="Siguiente">{I_SIG}</button>
    </div>
  </div>
  <div class="rail" id="rail-productos">{tarjetas}
  </div>
</section>

<section class="servicios" id="servicios" aria-labelledby="serv">
  <div class="wrap sec">
    <div class="sec-head">
      <div style="flex:1 1 520px"><p class="eyebrow">Servicios</p><h2 class="h2" id="serv">Del mar a tu cocina, con cadena de frío</h2></div>
      <p class="lead" style="flex:0 1 420px;margin:0">Depuramos las almejas en tanques de almacenamiento húmedo con temperatura controlada para que lleguen más limpias y con mayor vida útil en refrigeración.</p>
    </div>
    <div class="servicios-grid">{servicios}
    </div>
  </div>
</section>

<section class="wrap sec grid12" aria-labelledby="hist" style="align-items:center">
  <div class="historia-txt revelar">
    <p class="eyebrow">Quiénes somos</p>
    <h2 class="h2" id="hist">Nuestra historia</h2>
    <p class="script" style="font-size:clamp(36px,3.6vw,48px);margin-bottom:24px">el mar es nuestro hogar</p>
    <blockquote class="cita">“El mar es otro mundo, un mundo de silencio.”</blockquote>
    <p class="lead" style="margin-bottom:28px">Mi padre vivió sus primeros años de adolescencia en el puerto de Santa Rosalía, Baja California Sur, aprendiendo los oficios de la pesca. Con empeño, actitud de servicio y constancia inició su empresa, “Mariscos Meza”. En el 2021 decidimos llamarnos Alto Golfo.</p>
    <div class="hitos"><div><b>1987</b><span>Nace Mariscos Meza</span></div><div><b>2021</b><span>Nos llamamos Alto Golfo</span></div></div>
    <a class="link-flecha" href="{p}historia/">Leer la historia completa {I_FLECHA}</a>
  </div>
  <div class="historia-fotos revelar">
    <div class="foto alta">{pic(p, "costa", "Costa del Alto Golfo de California", "(max-width: 900px) 50vw, 25vw")}</div>
    <div class="foto baja">{pic(p, "panga-varada", "Panga varada en zona de cosecha de almejas", "(max-width: 900px) 50vw, 25vw")}</div>
    <div class="foto baja">{pic(p, "panga-mar", "Panga en el mar del Alto Golfo", "(max-width: 900px) 50vw, 25vw")}</div>
  </div>
</section>

<section class="rec-banda" aria-labelledby="rec">
  <div class="wrap sec">
    <div class="sec-head">
      <div>
        <p class="eyebrow">Recetario Alto Golfo</p>
        <h2 class="h2" id="rec">{len(recetas)} recetas con almeja Chione</h2>
        <p style="margin:12px 0 0;font-size:17px;color:#F1EFFE">Recetas de la Chef María Elena Huerta</p>
      </div>
      <a class="btn btn-blanco" href="{p}recetario/">Abrir recetario</a>
    </div>
    <div class="rec-mosaico">
      {mosaico("crema-de-almejas", "m6")}
      {mosaico("gyozas-rellenas-de-almeja", "m3")}
      {mosaico("clamtini-rojo", "m3")}
    </div>
  </div>
</section>
'''
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": "Alto Golfo Seafoods", "url": SITIO,
          "logo": SITIO + "/assets/img/logo-color.png", "email": EMAIL, "telephone": "+52 646 258 6705",
          "foundingDate": "1987", "address": {"@type": "PostalAddress", "addressLocality": "Ensenada", "addressRegion": "Baja California", "addressCountry": "MX"},
          "sameAs": list(REDES.values())}
    head = (f'<link rel="preload" as="image" href="assets/img/hero.jpg" imagesrcset="assets/img/hero-800.jpg 800w, assets/img/hero.jpg 1600w" imagesizes="100vw">\n'
            f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')
    return pagina("index.html", "Alto Golfo Seafoods · Almeja Chione del Alto Golfo de California",
                  "Empresa familiar desde 1987. Principal proveedor de almeja Chione en México: silvestre, cosechada a mano en la Reserva de la Biosfera del Alto Golfo. Pedidos por WhatsApp.",
                  cuerpo, "inicio", extra_head=head)


def productos():
    def ficha(x, p):
        if x["filas"]:
            filas = "".join(f'<div><dt>{k}</dt><dd>{e(v)}</dd></div>' for k, v in x["filas"])
            detalle = f'''<div class="datos">
        <div><span>Talla</span><b>{x["talla"]}</b></div>
        <div><span>Vida de anaquel</span><b>{x["vida"]}</b></div>
        <div><span>Refrigeración</span><b>2 a 7 °C</b></div>
      </div>
      <dl class="tabla">{filas}</dl>
      <div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:32px">
        <a class="btn btn-oro" href="{WA}" target="_blank" rel="noopener">{I_WA} Cotizar por WhatsApp</a>
      </div>'''
        else:
            detalle = f'''<div class="pendiente"><p style="margin:0 0 6px;font-weight:700">Ficha técnica en preparación</p>
        <p style="margin:0;font-size:15px;line-height:1.6;color:var(--texto)">Escríbenos para conocer disponibilidad, talla y presentación.</p></div>
      <a class="btn btn-oro" style="margin-top:24px" href="{WA}" target="_blank" rel="noopener">{I_WA} Preguntar disponibilidad</a>'''
        sci = f'<p class="sci">{e(x["sci"])}</p>' if x["sci"] else ""
        return f'''
<article class="wrap ficha" id="{x["id"]}">
  <figure><div class="foto">{pic(p, x["img"], x["nombre"], "(max-width: 900px) 100vw, 50vw")}</div><figcaption>{x["pie"]}</figcaption></figure>
  <div>
    <p class="eyebrow">{x["kicker"]}</p>
    <h2 class="h1" style="font-size:clamp(40px,4.4vw,60px)">{x["nombre"]}</h2>
    {sci}
    <hr class="rule">
    <p class="lead" style="margin-bottom:32px">{e(x["desc"])}</p>
    {detalle}
  </div>
</article>'''

    def cuerpo(p):
        chips = "".join(f'<a class="chip" href="#{x["id"]}">{x["nombre"]}</a>' for x in PRODUCTOS)
        return f'''
<header class="wrap cabecera">
  <div><p class="eyebrow">Productos · Fichas técnicas</p><h1 class="h1" style="font-size:clamp(44px,5.6vw,84px)">Moluscos bivalvos vivos y frescos</h1></div>
  <p class="lead" style="margin:0">Nos especializamos en el manejo y distribución de moluscos bivalvos, con los mismos estándares que usamos para la almeja Chione: cadena de frío estricta y depuración en tanques de almacenamiento húmedo con temperatura controlada. Así llegan más limpios y con mayor vida útil.</p>
</header>
<div class="wrap"><nav class="chips" aria-label="Productos">{chips}</nav></div>
{"".join(ficha(x, p) for x in PRODUCTOS)}
<section class="presentaciones" aria-labelledby="derivados">
  <div class="wrap sec grid12">
    <div style="grid-column:span 4"><p class="eyebrow">Presentaciones</p><h2 class="h2" id="derivados">Almeja Chione, como la necesites</h2></div>
    <div class="tres" style="grid-column:6 / span 7">
      <div><h3 class="h3" style="margin-bottom:10px">En su concha</h3><p>Almeja viva, capturada de manera silvestre, enjuagada y depurada.</p></div>
      <div><h3 class="h3" style="margin-bottom:10px">Almeja cocida</h3><p>Carne de almeja cocida, empacada al vacío. Ideal para reducir el tiempo de preparación.</p></div>
      <div><h3 class="h3" style="margin-bottom:10px">Caldo de almeja</h3><p>Concentrado derivado de la cocción de la almeja, sin ingredientes adicionados ni conservadores.</p></div>
    </div>
  </div>
</section>
'''
    return pagina("productos/index.html", "Productos y fichas técnicas · Alto Golfo Seafoods",
                  "Almeja Chione, ostión japonés, mejillón mediterráneo y más: fichas técnicas con origen, talla, vida de anaquel y manejo.",
                  cuerpo, "productos", og_img="chione-costal.jpg")


def recetario(recetas):
    def tarjeta(x, p, sizes):
        return f'''<a class="rec-card" href="{p}recetario/{x["slug"]}/"><div class="foto">{pic(p, x["slug"], x["titulo"], sizes)}</div>
        <p class="t">{x["titulo"]}</p><p class="s">{x["tiempo"]} · {x["porciones"].replace("Rinde ", "").replace("Para compartir ", "")}</p></a>'''

    def cuerpo(p):
        def grupo(sec):
            return [x for x in recetas if x["seccion"] == sec]
        return f'''
<header class="wrap cabecera">
  <div><p class="eyebrow">Recetario Alto Golfo</p><h1 class="h1" style="font-size:clamp(44px,6vw,92px)">Cocinar con almeja Chione</h1>
  <p class="script" style="color:var(--pizarra)">una probadita del mar</p></div>
  <div style="flex:1 1 400px"><p class="lead">En colaboración con la Chef María Elena creamos este recetario para resaltar el sabor de la almeja Chione. Nos basamos en recetas clásicas: desde la costa este de Estados Unidos, donde se perfeccionó el clam chowder, hasta el sur de Italia con la pasta alle vongole, sin dejar de lado las gyozas japonesas.</p>
  <p class="muted" style="margin:0;font-size:14px">Recetas de la Chef María Elena Huerta · Fotografía de Irazoki Virgen Martínez</p></div>
</header>
<div class="wrap"><nav class="chips" aria-label="Secciones del recetario">
  <a class="chip on" href="#para-compartir">Todas · {len(recetas)}</a><a class="chip" href="#para-compartir">Para compartir</a><a class="chip" href="#fuertes">Fuertes</a><a class="chip" href="#en-el-bar">En el bar</a><a class="chip" href="#manejo">Cómo manejar la almeja</a>
</nav></div>
<section class="wrap" id="para-compartir" aria-labelledby="h1s" style="padding-top:72px;padding-bottom:24px">
  <h2 class="h2" id="h1s" style="margin-bottom:32px">Para compartir</h2>
  <div class="rec-grid c4">{"".join(tarjeta(x, p, "(max-width: 560px) 100vw, 25vw") for x in grupo("para-compartir"))}</div>
</section>
<section class="wrap" id="fuertes" aria-labelledby="h2s" style="padding-top:72px;padding-bottom:96px">
  <h2 class="h2" id="h2s" style="margin-bottom:32px">Fuertes</h2>
  <div class="rec-grid c3">{"".join(tarjeta(x, p, "(max-width: 560px) 100vw, 33vw") for x in grupo("fuertes"))}</div>
</section>
<section class="bar" id="en-el-bar" aria-labelledby="h3s">
  <div class="wrap sec">
    <div class="sec-head"><h2 class="h2" id="h3s" style="flex:1 1 320px">En el bar</h2>
    <p style="margin:0;flex:2 1 480px;font-size:17px;line-height:1.7">Si hablamos de almejas y coctelería, no hay nada más emblemático que la combinación entre jugo de tomate y almeja. Añadimos vodka al clamtini rojo, mezcal y licor de chile al shot de almeja y, por qué no, pepino persa al clamtini verde.</p></div>
    <div class="rec-grid c3">{"".join(tarjeta(x, p, "(max-width: 560px) 100vw, 33vw") for x in grupo("en-el-bar"))}</div>
  </div>
</section>
<section class="wrap sec" id="manejo" aria-labelledby="h4s">
  <h2 class="h2" id="h4s" style="margin-bottom:40px">Cómo manejar la almeja</h2>
  <div class="manejo">
    <div><h3 class="h3" style="margin-bottom:10px">Almacenamiento</h3><p>Guarda las almejas en el refrigerador dentro de su malla o en un recipiente abierto (es importante que puedan respirar) con un trapo húmedo encima. Su tiempo de vida es de aproximadamente 6 días.</p></div>
    <div><h3 class="h3" style="margin-bottom:10px">Antes de cocinar</h3><p>Desecha las almejas que estén rotas y las que estén abiertas y no se cierren solas al tocarlas. Nuestras almejas en su concha ya fueron enjuagadas y depuradas; es recomendable enjuagarlas una vez más antes de cocinarlas.</p></div>
    <div><h3 class="h3" style="margin-bottom:10px">Al cocinar</h3><p>Las almejas se abrirán por sí solas al cocerse. Si alguna permanece cerrada, debe desecharse.</p></div>
  </div>
</section>
'''
    return pagina("recetario/index.html", "Recetario · Alto Golfo Seafoods",
                  "Diez recetas con almeja Chione de la Chef María Elena Huerta: almejas al vapor, crema de almejas, pasta alle vongole, clamtini y más.",
                  cuerpo, "recetario", og_img="crema-de-almejas.jpg")


def receta(x, recetas):
    def cuerpo(p):
        ing = ""
        for g in x["ingredientes"]:
            if g["grupo"]:
                ing += f'<h3>{e(g["grupo"])}</h3>'
            ing += "<ul>" + "".join(f'<li><label><input type="checkbox"><span>{e(i)}</span></label></li>' for i in g["items"]) + "</ul>"
        prep = ""
        for g in x["preparacion"]:
            if g["grupo"]:
                prep += f'<h3>{e(g["grupo"])}</h3>'
            prep += "<ol>" + "".join(f"<li><p>{e(s)}</p></li>" for s in g["pasos"]) + "</ol>"
        notas = "".join(f'<aside class="nota azul"><p class="k">Sugerencia de la chef</p><p class="v">{e(s)}</p></aside>' for s in x["sugerencias"])
        if x.get("maridaje"):
            notas += f'<aside class="nota lila"><p class="k" style="color:var(--pizarra)">Maridaje</p><p class="v">{e(x["maridaje"])}</p></aside>'
        mas = [y for y in recetas if y["seccion"] == x["seccion"] and y["slug"] != x["slug"]][:2]
        mas_html = "".join(f'''<a class="rec-card" href="{p}recetario/{y["slug"]}/"><div class="foto" style="aspect-ratio:4/3">{pic(p, y["slug"], y["titulo"], "(max-width: 560px) 100vw, 33vw")}</div>
        <p class="t">{y["titulo"]}</p><p class="s">{y["tiempo"]}</p></a>''' for y in mas)
        porciones = x["porciones"].replace("Rinde ", "")
        intro = f'<p class="lead" style="flex:1 1 380px;margin:0">{e(x["intro"])}</p>' if x["intro"] else ""
        return f'''
<article>
<header class="wrap" style="padding-top:48px">
  <a class="link-flecha" href="{p}recetario/#{x["seccion"]}" style="font-weight:600">{I_ATRAS} Recetario · {SECCIONES[x["seccion"]]}</a>
  <div style="display:flex;flex-wrap:wrap;gap:32px 72px;align-items:flex-end;margin-top:16px">
    <h1 class="h1" style="flex:1 1 520px;font-size:clamp(44px,6vw,88px)">{e(x["titulo"])}</h1>
    {intro}
  </div>
</header>
<div class="wrap"><div class="foto receta-foto">{pic(p, x["slug"], x["titulo"], "100vw", lazy=False)}</div></div>
<div class="wrap">
  <dl class="meta">
    <div><dt>Rinde</dt><dd>{e(porciones)}</dd></div>
    <div><dt>Tiempo</dt><dd>{e(x["tiempo"])}</dd></div>
    <div><dt>Sección</dt><dd>{SECCIONES[x["seccion"]]}</dd></div>
  </dl>
</div>
<div class="wrap receta-cuerpo">
  <section class="ingredientes" aria-labelledby="ing">
    <h2 class="h3" id="ing" style="font-size:32px">Ingredientes</h2>
    <p class="muted" style="margin:6px 0 16px;font-size:14px">Marca lo que ya tienes.</p>
    {ing}
    <a class="btn btn-oro" style="width:100%;margin-top:32px" href="{WA}" target="_blank" rel="noopener">{I_WA} Pedir almeja Alto Golfo</a>
  </section>
  <section class="pasos" aria-labelledby="prep">
    <h2 class="h3" id="prep" style="font-size:32px;margin-bottom:24px">Preparación</h2>
    {prep}
    {notas}
  </section>
</div>
</article>
<section style="background:var(--niebla)" aria-labelledby="mas">
  <div class="wrap sec" style="padding-top:96px;padding-bottom:96px">
    <h2 class="h2" id="mas" style="margin-bottom:32px">Más recetas · {SECCIONES[x["seccion"]]}</h2>
    <div class="rec-grid c3">{mas_html}
      <a class="rec-card" href="{p}recetario/" style="display:flex;flex-direction:column;justify-content:center;gap:14px;padding:32px;border:1.5px solid var(--gris-claro);border-radius:var(--r)">
        <img src="{p}assets/img/almeja-linea.png" alt="" width="56" height="56" loading="lazy"><p class="t" style="margin:0">Ver las {len(recetas)} recetas</p></a>
    </div>
  </div>
</section>
'''
    ld = {"@context": "https://schema.org", "@type": "Recipe", "name": x["titulo"], "description": x["intro"] or x["titulo"],
          "image": [f'{SITIO}/assets/img/{x["slug"]}.jpg'], "author": {"@type": "Person", "name": "María Elena Huerta"},
          "recipeYield": x["porciones"], "recipeCategory": SECCIONES[x["seccion"]],
          "recipeIngredient": [i for g in x["ingredientes"] for i in g["items"]],
          "recipeInstructions": [{"@type": "HowToStep", "text": s} for g in x["preparacion"] for s in g["pasos"]],
          "publisher": {"@type": "Organization", "name": "Alto Golfo Seafoods"}}
    head = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
    desc = (x["intro"][:155] + "…") if len(x["intro"]) > 156 else (x["intro"] or f'{x["titulo"]} con almeja Chione Alto Golfo.')
    return pagina(f'recetario/{x["slug"]}/index.html', f'{x["titulo"]} · Recetario Alto Golfo', desc, cuerpo, "recetario",
                  og_img=f'{x["slug"]}.jpg', extra_head=head)


def historia():
    def cuerpo(p):
        return f'''
<header class="hero" style="min-height:560px">
  {pic(p, "costa", "Costa del Alto Golfo de California", "100vw", lazy=False, cls="hero-media")}
  <div class="hero-sombra"></div>
  <div class="wrap hero-in">
    <div><p class="eyebrow rise">Quiénes somos</p><h1 class="h1 rise d1">Nuestra historia</h1><p class="script rise d2">el mar es nuestro hogar</p></div>
  </div>
</header>
<div class="articulo">
  <p>Mi padre vivió sus primeros años de adolescencia en el puerto de Santa Rosalía, Baja California Sur. Desde muy joven estrechó una relación con el mar, pues aprovechaba cualquier tiempo libre para aprender los oficios de la pesca. Junto con sus amigos de la escuela aprendió a bucear para pescar pulpo y callo y a pescar con arpón. La vida y la inquietud lo llevaron a Ensenada a iniciar una carrera profesional en el sector de salud, pero el mar siempre formó parte de su espíritu. “El mar es otro mundo, un mundo de silencio”, dice, al recordar que le hubiera gustado ser oceanólogo o biólogo marino, pero la vida lo llevó por otro camino.</p>
  <p>Con empeño, actitud de servicio y constancia, y el apoyo incansable de mi madre, así como de familiares y amigos, inició su empresa, “Mariscos Meza”, confiando en el mar como un proveedor bondadoso cuyos productos son de la más alta calidad.</p>
  <p>Hoy día somos una empresa consolidada en la región noroeste de México, al ser uno de los principales proveedores de almeja Chione. Nuestro producto se consume en todo México y Estados Unidos gracias a nuestros distribuidores.</p>
  <p>En el 2021 decidimos llamarnos “Alto Golfo”; elegimos este nombre para representar el lugar de origen de nuestro producto (la zona norte del Golfo de California). Trabajamos todos los días bajo los mismos valores con los que mi padre comenzó. Buscamos ser una empresa que represente los valores de Baja California.</p>
  <div class="hitos" style="margin-top:40px"><div><b>1987</b><span>Nace Mariscos Meza</span></div><div><b>2021</b><span>Nos llamamos Alto Golfo</span></div></div>
</div>
<section style="background:var(--niebla)" aria-labelledby="val">
  <div class="wrap sec">
    <h2 class="h2" id="val" style="margin-bottom:40px">Nuestros valores</h2>
    <div class="valores">
      <div><h3 class="h3" style="margin-bottom:10px">Sustentabilidad</h3><p class="lead">Cuidamos el mar; es nuestro hogar y proveedor.</p></div>
      <div><h3 class="h3" style="margin-bottom:10px">Compromiso y lealtad</h3><p class="lead">Cuidamos a nuestros colaboradores; su prosperidad es la nuestra.</p></div>
      <div><h3 class="h3" style="margin-bottom:10px">Actitud de servicio</h3><p class="lead">Servimos a nuestros clientes con constancia y atención al detalle; el éxito de sus negocios es el nuestro.</p></div>
    </div>
  </div>
</section>
<section class="wrap sec grid12" aria-labelledby="exp" style="align-items:center">
  <a href="{p}blog/un-diminuto-tsunami/" class="foto" style="grid-column:span 7;height:480px;display:block">{pic(p, "panga-mar", "Panga en el mar del Alto Golfo", "(max-width: 900px) 100vw, 58vw")}</a>
  <div style="grid-column:9 / span 4">
    <p class="eyebrow">Experiencias</p>
    <h2 class="h2" id="exp">Un diminuto tsunami</h2>
    <hr class="rule">
    <p class="lead">Una noche varados en la marea baja del Golfo de Santa Clara, aprendiendo a cosechar almejas con los almejeros. Texto publicado originalmente en <em>El Septentrión</em>.</p>
    <a class="link-flecha" href="{p}blog/un-diminuto-tsunami/">Leer el relato {I_FLECHA}</a>
  </div>
</section>
'''
    return pagina("historia/index.html", "Nuestra historia · Alto Golfo Seafoods",
                  "Empresa familiar desde 1987: de Mariscos Meza a Alto Golfo. El mar es nuestro hogar.", cuerpo, "historia", og_img="costa.jpg")


def tsunami():
    contenido = open(os.path.join(TOOLS, "contenido", "un-diminuto-tsunami.html"), encoding="utf-8").read()

    def cuerpo(p):
        return f'''
<article>
<header class="hero" style="min-height:620px">
  {pic(p, "panga-mar", "Panga en el mar del Alto Golfo", "100vw", lazy=False, cls="hero-media")}
  <div class="hero-sombra"></div>
  <div class="wrap hero-in">
    <div style="max-width:900px"><p class="eyebrow rise">Experiencias · Por Paulina Bojórquez</p><h1 class="h1 rise d1">Un diminuto tsunami</h1>
    <p class="rise d2" style="margin:16px 0 0;font-size:17px">Texto originalmente publicado en la revista cultural digital <em>El Septentrión</em>.</p></div>
  </div>
</header>
<div class="articulo">{contenido.replace("{{img}}", p + "assets/img/")}</div>
</article>
'''
    return pagina("blog/un-diminuto-tsunami/index.html", "Un diminuto tsunami · Alto Golfo Seafoods",
                  "Una noche varados en la marea baja del Golfo de Santa Clara, aprendiendo a cosechar almejas. Por Paulina Bojórquez.",
                  cuerpo, "historia", og_img="panga-mar.jpg")


def no_encontrada():
    def cuerpo(p):
        return f'''
<section class="wrap sec" style="text-align:center;min-height:50vh;display:flex;flex-direction:column;align-items:center;justify-content:center">
  <img src="{p}assets/img/almeja-linea.png" alt="" width="96" height="96">
  <h1 class="h2" style="margin-top:24px">Esta página se la llevó la marea</h1>
  <p class="lead" style="margin:16px 0 32px">Pero el mar siempre regresa. Vuelve al inicio o escríbenos.</p>
  <div style="display:flex;flex-wrap:wrap;gap:12px;justify-content:center"><a class="btn btn-azul" href="/">Ir al inicio</a><a class="btn btn-oro" href="{WA}">{I_WA} WhatsApp</a></div>
</section>'''
    return pagina("404.html", "Página no encontrada · Alto Golfo Seafoods", "Página no encontrada.", cuerpo)


def main():
    recetas = json.load(open(os.path.join(TOOLS, "recetas.json"), encoding="utf-8"))
    hechas = [inicio(recetas), productos(), recetario(recetas), historia(), tsunami(), no_encontrada()]
    hechas += [receta(x, recetas) for x in recetas]
    # URLs del sitio anterior en Squarespace
    viejas = {
        "nuestrahistoria/index.html": "historia/index.html",
        "servicios/index.html": "index.html#servicios",
        "contact-1/index.html": "index.html#contacto",
        "portfolio-2/index.html": "productos/index.html",
        "otros-productos/index.html": "productos/index.html",
        "blog/index.html": "recetario/index.html",
        "blog/cremadealmejas/index.html": "recetario/crema-de-almejas/index.html",
        "blog/risotto/index.html": "recetario/risotto-con-almejas-y-esparragos/index.html",
        "blog/gyozasalmeja/index.html": "recetario/gyozas-rellenas-de-almeja/index.html",
    }
    for vieja, nueva in viejas.items():
        redireccion(vieja, nueva)
    urls = [SITIO + "/" + (h[:-10] if h.endswith("index.html") else h) for h in hechas if h != "404.html"]
    with open(os.path.join(RAIZ, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        f.write("".join(f"  <url><loc>{u}</loc></url>\n" for u in urls))
        f.write("</urlset>\n")
    with open(os.path.join(RAIZ, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {SITIO}/sitemap.xml\n")
    print(f"{len(hechas)} páginas, {len(viejas)} redirecciones, sitemap con {len(urls)} URLs")


if __name__ == "__main__":
    main()
