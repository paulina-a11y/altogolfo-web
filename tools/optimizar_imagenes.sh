#!/bin/zsh
# Genera las imágenes web (JPEG progresivo en 2 tamaños) en assets/img a partir de las fuentes.
# Uso: zsh tools/optimizar_imagenes.sh
set -e
cd "${0:A:h}/.."
OUT=assets/img
mkdir -p $OUT
ID="$HOME/Documents/para-drive/Alto Golfo/IDENTIDAD ALTO GOLFO - FINAL"
FOT="$HOME/Documents/para-drive/Alto Golfo/FOTOS ALTO GOLFO"
VID="$FOT/Foto y video San Felo (Zoky)/Aereas/Dron 11.mp4"

foto() { # foto <origen> <nombre>
  sips -Z 1600 -s format jpeg -s formatOptions 70 "$1" --out "$OUT/$2.jpg" >/dev/null
  sips -Z 800 -s format jpeg -s formatOptions 68 "$1" --out "$OUT/$2-800.jpg" >/dev/null
}

# Hero: cuadro del video para que la transición foto→video sea continua
ffmpeg -loglevel error -y -ss 2 -i "$VID" -frames:v 1 -q:v 4 -vf scale=1920:-2 "$OUT/hero.jpg"
ffmpeg -loglevel error -y -ss 2 -i "$VID" -frames:v 1 -q:v 5 -vf scale=800:-2 "$OUT/hero-800.jpg"

# Productos y secciones (fuentes rescatadas de Squarespace)
foto "$FOT/Foto y video San Felo (Zoky)/FOTOS/Producto/Almeja 15.jpg" chione-costal
foto img/prod-ostion-1.jpg ostion
foto img/prod-mejillones.jpg mejillon
foto img/prod-reina-1.jpg reina
foto img/prod-patamula-roja-1.jpg pata-de-mula
foto img/tsunami-2.jpg cosecha
foto img/tsunami-1.jpg panga-mar
foto img/tsunami-3.jpg panga-varada
foto img/hero-historia.jpg costa

# Recetas
P="$FOT/Foto y video San Felo (Zoky) 2/FOTOS PLATILLOS"
P1="$FOT/Foto y video San Felo (Zoky)/FOTOS PLATILLOS"
foto "$P/Almejas al Vapor/$(ls "$P/Almejas al Vapor" | grep -iE '\.jpe?g$' | sed -n 3p)" almejas-al-vapor
foto "$P/Dip de Almeja /$(ls "$P/Dip de Almeja " | grep -iE '\.jpe?g$' | sed -n 3p)" dip-de-almeja
foto "$P/Almejas Rockefeller /$(ls "$P/Almejas Rockefeller " | grep -iE '\.jpe?g$' | sed -n 3p)" almejas-rockefeller
foto img/gyozas.jpg gyozas-rellenas-de-almeja
foto img/crema-1.jpg crema-de-almejas
foto "$P/Pasta a la Volgole/$(ls "$P/Pasta a la Volgole" | grep -iE '\.jpe?g$' | sed -n 3p)" pasta-alle-vongole
foto img/risotto.jpg risotto-con-almejas-y-esparragos
foto "$P/Clamtini Rojo/$(ls "$P/Clamtini Rojo" | grep -iE '\.jpe?g$' | sed -n 3p)" clamtini-rojo
foto "$P1/Clamtini Verde /$(ls "$P1/Clamtini Verde " | grep -iE '\.jpe?g$' | sed -n 3p)" clamtini-verde
foto "$P/Shot de almeja/$(ls "$P/Shot de almeja" | grep -iE '\.jpe?g$' | sed -n 3p)" shot-de-almeja

# Identidad
sips -c 627 2371 --cropOffset 381 481 "$ID/Logotipo1/Color/AltoGolfo1_Color.png" --out $OUT/logo-color.png >/dev/null && sips -Z 800 $OUT/logo-color.png >/dev/null
sips -c 627 2371 --cropOffset 381 481 "$ID/Logotipo1/Blanco/AltoGolfo1_Blanco.png" --out $OUT/logo-blanco.png >/dev/null && sips -Z 800 $OUT/logo-blanco.png >/dev/null
sips -Z 1600 "$ID/Gráficos/Texturas y mapa/AG_Mapa_Blanco.png" --out $OUT/mapa.png >/dev/null
sips -Z 2000 -s format jpeg -s formatOptions 65 "$ID/Gráficos/Texturas y mapa/AG_Fondo_Azul.png" --out $OUT/textura-mar.jpg >/dev/null
sips -Z 700 "$ID/Gráficos/AltoGolfo_Graficos_5.png" --out $OUT/grafico-ola.png >/dev/null
cp img/icono-almeja.png $OUT/almeja-linea.png
# Los íconos de servicios son SVG dibujados a mano (assets/img/icono-*.svg)
for i in 04:recetario; do
  sips -Z 160 "$ID/Iconos/AltoGolfo_Final-${i%%:*}.png" --out "$OUT/icono-${i##*:}.png" >/dev/null
done
sips -Z 512 "$ID/Iconos/AltoGolfo_Final-02.png" --out $OUT/favicon-512.png >/dev/null
sips -Z 180 "$ID/Iconos/AltoGolfo_Final-02.png" --out $OUT/apple-touch-icon.png >/dev/null
sips -Z 1200 -s format jpeg -s formatOptions 75 "$FOT/Foto y video San Felo (Zoky)/FOTOS/Producto/Almeja 15.jpg" --out $OUT/og.jpg >/dev/null
echo "listo: $(ls $OUT | wc -l) archivos, $(du -sh $OUT | cut -f1)"
