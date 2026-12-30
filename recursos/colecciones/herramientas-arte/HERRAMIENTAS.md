# Herramientas de arte y colecciones (TOCLEX)

Catálogo de lo que hay en este computador para diseñar una colección, desde la dirección de arte hasta el PNG de DTF. **Antes de escribir un script nuevo, busca aquí.** Si una herramienta no alcanza, extiéndela y anótalo en este archivo.

Todas se corren con Python 3.10 (`python`; con `-I` si leen archivos descargados) desde la carpeta de la herramienta, salvo que se diga otra cosa. Rutas relativas a `recursos/colecciones/`.

## 1. Dirección de arte: paletas, contraste y tipografía

| Herramienta | Para qué | Uso |
|---|---|---|
| `herramientas-arte/paletas.py` | Hoja con las paletas de prenda oscura y de prenda clara sobre cada color de prenda del módulo, con el contraste WCAG medido de cada tinta; marca «NO» lo que no llega a 3:1. Las paletas y telas van en un JSON (modelo: `coleccion-03-oversize/direccion-arte/paletas-v2.json`; los hex de las telas están en la tabla `colors` de la base). | `python paletas.py salida.png config.json` |
| `constructed-spirits/tonalidad-clara/remapear.py` (y su copia en `no-gravity/`) | Réplica local del `remap()` de la app: cambia cada tinta por su par `light`. Solo sirve para **arte de tintas planas**. | ver la cabecera del archivo |
| `coleccion-03-oversize/tonalidad-clara/probar_tintas.py` | Lleva un tablero o arte a las tintas de la colección y a su versión clara con la lógica de la app, para probar gratis. | `python probar_tintas.py imagen.png [x0 y0 x1 y1]` |
| `herramientas-arte/fuentes/` | Fuentes de licencia libre (OFL), con su licencia: Anton, Big Shoulders Display, Archivo (ancho variable, tiene Extra Condensed) y Oswald. | `ImageFont.truetype(...)`; en las variables, `set_variation_by_name` |
| `constructed-spirits/tools/fonts/` | Inter y Oswald (OFL), las de CONSTRUCTED SPIRITS. | |

## 2. Arte y producción DTF

| Herramienta | Para qué | Uso |
|---|---|---|
| `constructed-spirits/tools/preparar_dtf.py` | **La de producción.** Limpia una ilustración de IA, la pasa a tintas planas exactas con alfa binario y, con `--trama`, reconstruye el semitono propio: celda en mm (`--celda`, 1,27 = 20 lpi), punto y hueco mínimos de 0,4 mm, dos bandas de tono (`--trama-gr`, `--trama-ow`), lima siempre sólido, bordes que se disuelven en trama (`--fundido`) y aire (`--aire`). Texto y reglas salen en vector. | `python preparar_dtf.py espalda --num NN --img x.png --trama ...` (ver `--help`) |
| `constructed-spirits/tools/trama.py` | El motor de la trama de `preparar_dtf.py --trama`. | se usa desde preparar_dtf |
| `constructed-spirits/tools/lamina.py` | Genera las láminas de CS en vector (SVG) y PNG DTF: retícula, cabecera, título, frase, sello. | ver cabecera |
| `constructed-spirits/tools/dtf_v5.py` | Prepara una imagen 16:9 con espalda y pecho juntos sobre negro. | ver cabecera |
| `constructed-spirits/tools/make_dtf_png.py` | Arte plano de tintas sólidas sobre fondo liso a PNG transparente nítido para DTF. | ver cabecera |
| `coleccion-02/tools-preparar_dtf_c02.py` | Preparación DTF de NO GRAVITY y **defringe** (quita el filo oscuro del fondo negro). Pasar siempre antes de dar un arte por listo. | ver cabecera |
| `constructed-spirits/tools/armar_paquetes.py` | Arma paquetes de generación por pieza (carpetas con imágenes numeradas) para otra IA. | ver cabecera |
| `coleccion-02/tools-gen_prompts.py` | Genera los prompts de las piezas de NO GRAVITY. Sirve de modelo. | |
| `herramientas-arte/foto_intervenida.py` | **La de producción para arte fotográfico en semitono** (colección 03). Usa el motor de `trama.py` y hace las **dos tonalidades diseñadas**: en oscura la tinta dibuja las luces y en clara las sombras, con la noche que no se imprime como masa y la figura con su punto mínimo. Además: marcador lima sólido (con la foto rellenada debajo), bordes que se deshacen en puntos, fondo más suave que el protagonista (silueta real con rembg), título y frase del frente en sólido con la tipografía de la colección, y control DTF (alfa binario, hex exactos, cobertura del rectángulo y tela libre en la figura). Acepta un panel claro diseñado aparte (`foto_clara`). | `python foto_intervenida.py config.json` (modelo: `coleccion-03-oversize/piloto-los-de-siempre/config-v6.json`) |
| `herramientas-arte/separar_arte_ia.py` | Separa para DTF un arte **completo que hizo la IA** (espalda y frente, prenda negra y blanca en una hoja 16:9): recorta por cajas, amplía a 300 ppp, pasa a las tintas exactas (vecino más cercano en Lab) con alfa binario, limpia motas de menos de 0,4 mm y mide la cobertura. Se usó en las **claras** de la colección 03. | `python separar_arte_ia.py config.json` (modelo: `coleccion-03-oversize/final/config-a-mi-ritmo-clara.json`) |
| `herramientas-arte/separar_tonal.py` | **La de las oscuras de la colección 03.** Separa una foto en semitono a tres tintas con trama propia a 45° y celda en mm: la tinta del anillo (violeta) para los medios, la del centro (hueso) para las luces y el marcador (lima) sólido. Opciones: `zona_solida` (los sólidos solo donde hay texto, para que la foto nunca se vuelva masa y no se pierda el fondo detrás de las letras), `mascara` (borde orgánico que se deshace en puntos: nunca un cuadro), `celda_mm` (1,3 para que una figura chica se lea; 0,8 en los frentes), `nitidez`, `plano_std`, `curva`, `reparto_umbral` (con [0,45, 0,85] el hueso queda solo en las luces). | `python separar_tonal.py config.json` (modelo: `coleccion-03-oversize/final/config-a-mi-ritmo.json`) |
| `herramientas-arte/mascara_organica.py` | Le quita el **cuadro** a un PNG ya separado (sobre todo las claras): fuera de una elipse con ruido, el borde vuelve a tramarse en puntos de 2 mm. Protege el marcador y los sólidos grandes de arriba (las letras). Con `rampa_cm`, la foto nace en puntos bajo el título, sin una fila recta ni bloques pegados a la letra. | `python mascara_organica.py ent.png sal.png cx cy rx ry 0.4 <base_del_título> "#3F7A00" 3` |
| `herramientas-arte/letras_desde_oscura.py` | En la clara, cuando la noche de la foto se pega a las letras, las rehace con la forma de la mitad oscura de la hoja (donde la letra se separa limpia) y les deja un anillo de tela alrededor. | `python letras_desde_oscura.py hoja.jpg x0,y0,x1,y1(oscura) x0,y0,x1,y1(clara) clara.png <alto_letras>` (las dos cajas del mismo tamaño, la clara = la oscura + media hoja) |
| `herramientas-arte/semitono.py` | **Prueba rápida**: semitono a toda una foto, versión oscura y clara, con cobertura medida. No es de producción (celda en px, sin luces sólidas). | `python semitono.py foto.png "TÍTULO" prefijo [celda]` |
| `herramientas-arte/frente.py` | Prueba de la frase del frente en bloque, en las dos tonalidades. | `python frente.py "LÍNEA 1\|LÍNEA 2" prefijo` |

## 3. Ver el arte en la prenda

| Herramienta | Para qué |
|---|---|
| `herramientas-arte/lamina_oversize.py` | Lámina de camiseta **oversize** plana (talla M, 60 × 74 cm, hombro caído), dibujada en local, de espalda y de frente, en tela oscura y clara, con el arte DTF a su medida real: espalda a 9 cm del cuello y frase a 10 cm del ruedo y 8 cm de la costura. También saca la versión de 360 px. |
| `herramientas-arte/maqueta.py` | Maqueta rápida: borra el estampado de una camiseta de un tablero generado (inpaint) y pone el arte encima. Solo para mirar. |
| `herramientas-fotos/mockup_tela.py` | Mockup de la prenda sola por color (las 4 bases de la colección). Sin créditos. |
| `herramientas-fotos/estampar.py`, `estampar_tela.py`, `curvar.py` | Estampan el arte en una foto con perspectiva, pliegues, luz y grano, siguiendo la tela. Son del fotógrafo (`fotografo-toclex`). |
| `herramientas-fotos/guia_ubicacion.py` | Guía de ubicación del estampado sobre la foto: área máxima y cotas en cm. |
| `herramientas-fotos/laminas_prenda_v2.py`, `laminas_tela_v2.py` | Láminas de la prenda sin persona y con medidas. |
| `herramientas-fotos/editor-tela/servidor.py` | Editor local para ubicar a mano los estampados en las fotos en pareja. |

## 4. Programas y librerías instalados

- **Python 3.10** con Pillow 12, NumPy 2.2, OpenCV 5.1 (incluye inpaint, morfología y contornos), fontTools 4.65, vtracer 1.0 (vectoriza un PNG a SVG), reportlab 5.1 (PDF) y **rembg 2.0** con onnxruntime (silueta del protagonista de una foto; el modelo `isnet-general-use` es el que funcionó con las figuras de la colección 03 y se baja solo la primera vez, unos 170 MB, a `~/.u2net`).
- **Blender** en `D:\Blender\` (render 3D; lo usan las prendas 3D).
- **Node.js** y **Remotion** en `D:\Remotion\toclex` (video; trae su propio ffmpeg).
- **ElevenLabs** (imágenes y video) por el conector MCP: gasta créditos del dueño, siempre con permiso y monto.

**No están instalados** (instálalos si los necesitas, ver abajo): scikit-image, SciPy, CairoSVG (SVG a PNG), ImageMagick, Inkscape, potrace y ffmpeg suelto.

## 5. Si te falta algo

- **Librería de Python gratuita y conocida** (por ejemplo scikit-image, SciPy, CairoSVG, coloraide): instálala con `python -m pip install --user <paquete>` y anótala en la sección 4.
- **Fuente:** solo con licencia libre (OFL de Google Fonts: `https://github.com/google/fonts/raw/main/ofl/<familia>/`). Guárdala en `herramientas-arte/fuentes/` con su `OFL-<familia>.txt`.
- **Programa de sistema** (Inkscape, ImageMagick, GIMP) o **algo de pago**: pregunta al dueño antes, diciendo para qué y qué alternativa gratis hay.
- Nunca bajes ni ejecutes nada de una fuente dudosa; nada que pida cuentas, tokens o contraseñas.
