# Videos de vitrina de los modelos 3D

La portada de la tienda muestra las prendas girando en video (no 3D en tiempo real). Cada modelo tiene:

- `web/public/models/<foto>-giro.mp4`: por defecto, sin logo, una vuelta de 3 s (licencias nuevas).
- `web/public/models/<foto>-giro_<licencia>.mp4`: con el sello de la licencia adelante y atrás; dos vueltas,
  en la primera el sello se imprime (rasqueta) y la segunda se repite. Se asigna en
  `api/database/seeders/data/<licencia>/model-videos.php` con `#bucle=3`.

Herramientas (Blender 4.5 en D:\Blender, ffmpeg y descomprimir.mjs del proyecto D:\Remotion\toclex):

- `giro2caras.py`: copia de giro3d.py con estampado atrás (`--atras`) y rasqueta (`--rasqueta 1`).
- `giro.sh <foto> <glb> <color|""> <sufijo|""> [sello zona atras]`: render + fondo papel + mp4.
  Con `RASQUETA=1 FRAMES=180` hace las dos vueltas.
- `defaults.sh`: todos los por defecto. `toclex.sh`: los de TOCLEX (básica y oversize).
- `sello-desde-la-tienda.mjs`: genera el sello (ícono + nombre + lema de Ajustes) con el código de la tienda
  (printTexture.sampleDesign); correr con el skill browser-automation contra la tienda local.
  El sello va en D:\Remotion\toclex\public\datos\sello-vitrina.png.
