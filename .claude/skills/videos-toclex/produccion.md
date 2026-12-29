# Producción

Todo desde `D:\Remotion\toclex`.

## Datos y modelos

- `node tools/toclex.mjs datos` → `public/datos/`:
  - `marca.json`: colores, logos, web, redes.
  - `productos.json`: id, nombre, precio, foto de frente y de espalda.
  - `personalizables.json`: plantillas con su `modelo3d`, colores, precio desde y la URL del `.glb`.
  - `modelos3d.json`: todos los modelos 3D de la tienda (`toclex.com/models/catalogo.json`).
- La API sale de producción por defecto. En pruebas: `TOCLEX_API=http://localhost:8000/api` y
  `TOCLEX_WEB=http://localhost:5173`.

## Giro 3D (escena `giro3d`)

Los `.glb` de la web vienen comprimidos (meshopt) y Blender no los abre directamente:

```
node tools/descomprimir.mjs <url del glb de personalizables.json> public/modelos/<clave>.glb
D:\Blender\blender-4.5.17-windows-x64\blender.exe -b -P tools/giro3d.py -- --glb public/modelos/<clave>.glb --salida public/giros/<clave>-<color> --color "#1A1A1A" --cuadros 90
```

- 90 cuadros son una vuelta en 3 s (≈2,5 min de render). En el guion: `"giro": "giros/<clave>-<color>"`.
- El color se aplica al material de la prenda ("camiseta" o "imprimible"). Usar los colores reales de
  la plantilla (`personalizables.json`).
- Contraste: prenda oscura con fondo `claro` o `acento`, o con `focos` (la escena le pone luz detrás).
- No cerrar procesos de Blender que no sean los propios.
- Revisar un cuadro (`public/giros/…/0010.png`) antes de usarlo: que el modelo esté completo y no salga quemado.

## Diseño estampado en el 3D

`giro3d.py --diseno public/datos/logo.png --zona "x,z,ancho"` proyecta la imagen desde el frente sobre el
material imprimible (solo caras de adelante; gira pegada al modelo). Zonas probadas: camisetas `0.5,0.7,0.36`,
buzo `0.5,0.64,0.36`, gorra `0.5,0.6,0.5`, taza `0.45,0.5,0.55`, plancha `0.5,0.5,0.75`. Logo oscuro
(`logo.png`) en prendas claras y `logo-oscuro.png` en oscuras. Para la vitrina: `--ancho 450 --alto 550`
(`tools/giros-vitrina.sh` hace todos). Modelos ya descomprimidos en `public/modelos/`.

## Voz

Chatterbox local en `D:\laragon\www\chatterbox` (acceso "Estudio de voz" en el escritorio), modelo latino
(es-mx-latam). `tools/narrar.mjs` narra con el rol del guion (~1 min por frase en CPU; cierra Docker si hace falta
liberar la máquina) y reutiliza lo ya narrado. `tools/voces.mjs <rol>` crea o rehace la muestra de un rol.
`tools/narrar-locutor.mjs` usa el programa de los videos de reflexión (bar2d) si se necesitan sus voces.

## Render

```
npx remotion render src/index.ts Toclex out/<nombre>.mp4 --props=guiones/<nombre>.json
```

- Un cuadro suelto para revisar rápido:
  `npx remotion still src/index.ts Toclex out/c.png --frame=<n> --props=guiones/<nombre>.json --scale=0.4`.
- Vista en vivo para ajustar: `npm run studio`.
- El límite de subida es de 100 MB. Un video de 20 s pesa unos 7 MB.

## Revisión (antes de subir)

Extraer 6-9 cuadros, uno por escena (`npx remotion ffmpeg -ss <s> -i out/x.mp4 -frames:v 1 out/cuadros/n.png`),
juntarlos en una página HTML y tomarle captura con la skill browser-automation. Verificar:

- Textos dentro de la zona segura (220 px arriba, 320 abajo), sin cortes y sin tapar la prenda.
- Fotos reales que cargaron (sin cuadros vacíos) y modelo 3D visible.
- Precios correctos o apagados según `mostrarPrecio`.
- Fondos y transiciones variados.
- El cierre con la web y las redes.

Si algo falla, corregir el guion o la escena y volver a renderizar.

## Subir

```
node tools/toclex.mjs subir out/<nombre>.mp4 --titulo "…" --texto "…" --hashtags toclex,madewithintention,… --productos 21,17 --guion <nombre>
```

- Queda en **Social Media → Galería** y en `guiones/registro.jsonl`. Desde la Galería el usuario copia
  el texto, lo descarga o lo borra.
- Errores: 401 = token vencido o revocado (que el usuario cree otro en Administración → Configuración → Conexiones); 429 = esperar un minuto.

## Mejorar el estudio

Si se agrega una escena o un fondo: tipo en `src/tipos.ts`, componente en `src/escenas.tsx` (o
`src/ui.tsx`), caso en `Cuerpo` de `src/Video.tsx`, y documentarlo en `guiones.md`. Correr
`npx tsc --noEmit -p .` antes de renderizar.
