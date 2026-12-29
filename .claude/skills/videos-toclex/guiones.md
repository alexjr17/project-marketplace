# Cómo escribir un guion

Un guion es `guiones/<nombre>.json` (nombre en minúsculas con guiones). Formato 1080×1920, 30 fps.
Tipos exactos en `src/tipos.ts`; escenas en `src/escenas.tsx`.

```json
{
  "titulo": "Hoodies para el frío",
  "mostrarPrecio": true,
  "fondo": "focos",
  "musica": "musica/pista.mp3",
  "escenas": [
    { "tipo": "gancho", "segundos": 2, "texto": "El frío llegó con estilo", "sub": "Hoodies nuevos" },
    { "tipo": "producto", "segundos": 3, "producto": 21, "etiqueta": "NUEVO" },
    { "tipo": "cierre", "segundos": 3.5, "cta": "Compra ya" }
  ]
}
```

- `mostrarPrecio: false` apaga el precio en todo el video (no hay que quitarlo escena por escena).
- `musica` es opcional: un archivo que el usuario ponga en `public/musica/`. No inventar ni descargar
  música; sin pista, el video va sin audio (el usuario la agrega al publicar).
- Cada escena acepta `fondo` y `transicion`; si no se ponen, se alternan solos.
- **Voz**: cada escena acepta `voz` (frase narrada) y `emocion` (`intensa` | `alegre` | `normal` | `calma`).
  El guion elige la voz con `"locutor": "<rol>"` (ver **Reparto de voces**). Correr
  `node tools/narrar.mjs guiones/<nombre>.json` antes de renderizar: llena `vozAudio` y `vozSegundos` y la escena
  se alarga sola. Frases cortas y naturales, en español de Colombia; escribir "toclex punto com".
  Con voz el video puede pasar de 25 s (presentaciones ~35 s).

## Reparto de voces (elegir según el video; el usuario delegó la elección)

Definido en `voces/reparto.json` (muestras en `D:\laragon\www\chatterboxoces\locutores\`, página de
escucha `escuchar.html`). Todas clonadas con Chatterbox latino; nunca edge-tts directo (suena robótico) ni la voz
del usuario (no sirve para publicidad).

| rol | voz | para qué videos |
|---|---|---|
| `anuncio-mujer` | Salomé (CO) | Publicidad, lanzamientos, presentación de la tienda o de productos. Voz principal de la marca. |
| `anuncio-hombre` | Sebastián (VE) | Publicidad con voz masculina, joven y enérgica. Alternar con `anuncio-mujer` entre videos. |
| `produccion` | Gonzalo (CO), cálido | Detrás de cámaras: taller, corte, estampado, confección, empaque. |
| `tutorial` | Andrea (EC), didáctica | Cómo personalizar, cómo comprar, tallas, cuidado de prendas, uso de la página. |
| `oferta` | Alonso (US), urgente | Descuentos, temporadas, promociones con tiempo límite, sorteos. |
| `marca` | Jorge (MX), sereno | Historia de TOCLEX, valores, contenido institucional de las páginas. |

Emoción por escena para que todo sea gancho: abrir y cerrar con `intensa`, el cuerpo `alegre`, los datos de
confianza (pago, envíos) `normal`, lo emotivo o de taller `calma`. Si ninguna voz encaja, crear un rol nuevo en el
reparto (voz `base` de edge-tts + `estilo`) y `node tools/voces.mjs <rol>`; mostrar la muestra al usuario.

## Escenas

| tipo | Para qué | Campos |
|---|---|---|
| `gancho` | Primer 1,5-2,5 s: detener el scroll | `texto` (máx. ~6 palabras), `sub` |
| `producto` | Un producto con foto, nombre y precio | `producto` (id), `vista` frente/espalda, `texto`, `etiqueta` |
| `detalle` | Acercamiento a la tela, el estampado o la espalda | `producto`, `vista`, `x`/`y` (0-1, punto a acercar), `zoom` (1.6-2.4), `texto` |
| `coleccion` | 2-4 productos en cuadrícula | `productos` [ids], `texto` |
| `giro3d` | Prenda personalizable girando en 3D | `giro` (carpeta en public), `plantilla` (id), `cuadros`, `escala`, `texto`, `sub`, `subida` (nombre de archivo: barra "subiendo tu diseño"), `giroDiseno` (giro con el diseño: aparece estampado al terminar la subida, cuando la prenda queda de frente) |
| `vitrina` | Un modelo 3D de cada tipo girando con el mismo diseño, en cuadrícula 2×3 | `texto`, `modelos` [{`giro`, `nombre`, `escala`}] |
| `web` | La tienda en el navegador: se escribe la dirección y aparece el producto con "Comprar" | `producto`, `texto` |
| `lista` | Pasos o beneficios (máx. 4-5) | `titulo`, `puntos` |
| `oferta` | Número grande del descuento | `valor`, `texto`, `codigo` |
| `comparar` | A o B: dos productos en igualdad de condiciones | `a`, `b`, `texto` |
| `confianza` | Pago seguro y envíos: candado que se cierra, medios de pago y zonas de envío | `texto`, `sub`, `pagos` [textos], `envios` |
| `cierre` | Siempre al final: logo, lema, botón, web y redes con íconos | `cta`, `texto` |

Fondos: `oscuro`, `focos` (luz que barre), `claro`, `acento` (verde con ondas), `rejilla` (piso en
perspectiva que avanza), `diagonal` (franjas que se mueven).
Transiciones: `deslizar`, `subir`, `zoom`, `cortina`, `fundido`.

## Reglas (lo que el usuario ya pidió)

- **Siempre la web y las redes**: el `cierre` va en todos los videos. Si el guion es de la tienda o de
  compra, sumar una escena `web`.
- **Nada de letras encima de la prenda**: los textos van arriba o abajo de la foto, nunca sobre ella.
  La única excepción es `detalle`, con el texto abajo sobre el degradado. No es un video con narrador:
  textos cortos, no subtítulos.
- **Variedad**: no repetir el mismo fondo dos escenas seguidas, alternar transiciones, mezclar tipos
  (nunca 4 `producto` seguidos: intercalar `detalle`, `coleccion`, `giro3d`, `web`). Nada de bases,
  aros ni plataformas raras bajo los modelos 3D.
- **Igualdad en comparaciones**: `comparar` y `coleccion` ponen todo con el mismo tamaño y encuadre.
- **Productos reales**: solo ids de `public/datos/productos.json` y `personalizables.json`. Revisar que
  tengan foto (la salida de `datos` marca "SIN FOTO"). Los precios salen de los datos; nunca escribirlos
  a mano en un texto.
- **Tono de TOCLEX**: minimalista, urbano, directo y sin exagerar; sin promesas exageradas ni muchos
  emojis. Lema: "Made with intention". Textos en español de Colombia.
- **Duración**: 12-25 s en total. Gancho de 1,5-2,5 s, escenas de 2,5-4 s y cierre de 3-3,5 s.

## Estructuras que funcionan (variarlas)

- **Lanzamiento**: gancho → producto → detalle → producto (espalda) → web → cierre.
- **Colección**: gancho → coleccion → producto → producto → oferta → cierre.
- **Personalizable**: gancho ("Hazla tuya") → giro3d → lista (cómo se personaliza) → web → cierre.
- **Oferta**: oferta → coleccion → producto → web → cierre.
- **A o B**: gancho → comparar → producto A → producto B → cierre ("Comenta A o B").
- **La tienda**: gancho ("¿Ya conoces nuestra tienda?") → web → coleccion → lista (así compras) → cierre.
- **Presentación de la página** (`guiones/presentacion-pagina.json`): gancho → web → coleccion → giro3d → lista → confianza → cierre.

Datos reales para `confianza`: el pago es solo Wompi (tarjeta crédito/débito, PSE, Nequi) y se envía a Sucre,
Córdoba, Bolívar, Atlántico, Antioquia y Cundinamarca. Confirmarlos en `/api/settings/public` antes de usarlos.

## Texto del post (al subir)

- `--texto`: 1-3 frases en el tono de la marca, con la web al final. Sin hashtags dentro.
- `--hashtags`: 3-6, siempre `toclex` y `madewithintention`, más los del producto (hoodies, gorras,
  streetwear, ropapersonalizada…).
- `--productos`: los ids que aparecen, para que quede la trazabilidad en la Galería.
