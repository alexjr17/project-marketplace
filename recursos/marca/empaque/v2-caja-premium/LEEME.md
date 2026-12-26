# Kit de empaque de TOCLEX · Versión 2: Caja premium (NO SE USA TODAVÍA)

Esto es lo que recibe el cliente cuando le llega su pedido. Es de la marca, no de una colección. Usa el logo oficial (`web/public/brand`, leído del SVG en vector y sin redibujar), los colores del brand board (Charcoal #1F1D1E, Off-White #F3F3EE, Graphite #747474 y Elegant Lime #ABD04C, este último solo como acento), Inter y el eslogan «Hazlo tuyo».
> **Versión 2 · no se usa todavía.** Es la caja premium troquelada a medida, impresa a 2 tintas por ambas caras. La versión en uso es la 1 (`../v1-economica/`). Esta carpeta se puede entregar sola a la imprenta. Los scripts están en `../plantillas/`: esta versión se regenera con `build_empaque.py`.

Todo se hizo en local, sin IA y sin gastar créditos.

Usa el mismo sistema gráfico del kit de redes (`recursos/marca/redes`): líneas finas que cruzan la pieza de lado a lado, la franja Charcoal · Graphite · Lima, etiquetas en mayúsculas espaciadas en las esquinas y una raya corta lima. Por eso cada pieza se reconoce como TOCLEX aunque no se vea el logo.

## 1. Una sola caja en seis tamaños

Todos los productos van en **la misma caja**: un mailer autoarmable tipo FEFCO 0427, con paredes dobles, pestañas de anclaje, tapa con lengüeta y muesca para el pulgar. Lleva el mismo diseño por fuera y por dentro. **Entre un producto y otro solo cambia el tamaño del molde.** Lo que cada producto necesita aparte va como inserto dentro de la misma caja, o como sticker.

| Carpeta | Medida interna (largo × ancho × alto) | Lleva | Extras |
|---|---|---|---|
| `cajas/01-prendas` | 30 × 23 × 6 cm | Suéter básico, camiseta, blusón, suéter oversize (1 o 2 doblados) | — |
| `cajas/02-abrigo` | 35 × 27 × 10 cm | Hoodie, buso | — |
| `cajas/03-gorra` | 28 × 21 × 14 cm | Gorra | `inserto-gorra-base-y-puente.pdf` + `carton-forma-gorra-23x11cm.pdf` |
| `cajas/04-mug` | 13,5 × 10 × 12 cm | Mug de 11 oz | `inserto-mug-plataforma.pdf` + sticker Frágil |
| `cajas/05-cuadro` | 42 × 32 × 5,2 cm (**ejemplo** para un cuadro de 30 × 40 × 4 cm) | Cuadro vertical u horizontal: es la misma caja y el cuadro va girado | `esquinero-…pdf` (4 por caja) + sticker Frágil |
| `cajas/06-tote` | 32 × 26 × 3 cm | Tote bag doblada | — (es la misma caja con poca altura) |

Cambios frente a la tabla propuesta, con su razón:
- **Gorra: 28 × 21 cm en vez de 22 × 20.** Una gorra de 6 paneles mide unos 19–20 cm de ancho y 26–28 cm de largo contando la visera. En 22 × 20 la visera tendría que ir doblada.
- **Mug: 13,5 cm de largo en vez de 12.** Un mug de 11 oz mide unos 8,2 cm de diámetro y unos 12 cm con el asa. Con el inserto hacen falta 1,5 cm más para que el asa no toque la pared.
- **Prendas: 6 cm de alto, como en la tabla.** Caben 2 camisetas básicas, o 1 oversize, con el papel seda. Para 2 oversize se aprieta. Si se vuelven frecuentes, se puede subir a 7 cm con `python mailer.py --largo 300 --ancho 230 --alto 70 --tipo prendas`.
- **Tote: va en la misma caja a 3 cm de alto**, sin un sobre aparte, para que la familia sea una sola.

**Cada PDF de caja** está a escala 1:1 y tiene 2 páginas:
1. **Cara exterior.** Charcoal a sangre con el logo claro.
2. **Cara interior.** El plano va en espejo porque se ve desde adentro.

Cada PDF trae 4 capas reales (OCG):
- «Arte»: lo que se imprime.
- «Troquel-Corte»: rojo, línea continua, tinta directa `Troquel-Corte`.
- «Troquel-Doblez»: cian, línea discontinua, tinta directa `Troquel-Doblez`.
- «Notas»: cotas, leyenda y cajetín. No se imprime.

Las líneas del troquel van en sobreimpresión. El sangrado es de 3 mm alrededor de todo el contorno.

### Qué dice la caja
- **Tapa por fuera:** es la portada de Facebook llevada a la caja. Tiene:
  - la retícula de líneas finas;
  - el logo claro al centro con la raya lima;
  - «HAZLO TUYO»;
  - en las esquinas: «PRENDAS CON IDENTIDAD», «TOCLEX.COM», «MADE WITH INTENTION» y «@TOCLEX.BRAND»;
  - la franja Graphite + Lima en la celda derecha.
- **Paredes:**
  - frente: «HAZLO TUYO»;
  - costados: TOCLEX / HAZLO TUYO y toclex.com/redes / REDES Y WHATSAPP;
  - atrás: «HECHO EN COLOMBIA · MADE WITH INTENTION».
- **Fondo por fuera:** el ícono y «Ropa con temáticas que te representan y prendas personalizadas».
- **Tapa por dentro (el momento de abrir):**
  - «**Ya es tuyo.**» con el punto en lima;
  - debajo: «Las mejores ideas no se quedan en la mente. Se crean. Se usan. Se viven.»;
  - la franja vertical del brand board;
  - «MUÉSTRANOS CÓMO LO LLEVAS · toclex.com/redes».
- **Por dentro:** la pared de atrás dice «SE CREAN · SE USAN · SE VIVEN». En el fondo, que aparece al sacar la prenda, van el ícono y «HECHO EN COLOMBIA».
- El diseño se ubica en fracciones de cada panel y se escala con el tamaño: en una caja más grande o más chica se ve igual. Los textos nunca bajan de 5,5 pt.

### Material recomendado
- **Microcorrugado flauta E (≈1,5 mm), liner blanco por fuera y por dentro.** No la recomiendo kraft: el Charcoal a sangre sobre kraft queda café y sucio, y la lima pierde fuerza. Si el presupuesto obliga a kraft, la versión correcta es otra: sin fondo, solo el logo y los textos en Charcoal a 1 tinta.
- **Tintas:**
  - exterior a 2 tintas directas: Charcoal y Lima (el blanco del cartón hace de Off-White);
  - interior a 2 tintas: Charcoal y Lima. La lima solo va en el punto de «Ya es tuyo.» y en la franja. Para ahorrar, el interior puede ir a 1 tinta y la lima pasa a Charcoal al 40 %.
- **Referencias Pantone** (aproximadas; confirmarlas con la guía física de la imprenta): Charcoal ≈ Pantone 419 C o negro enriquecido (C40 M30 Y30 K100). Lima ≈ Pantone 2299 C (C35 M0 Y85 K0).
- **Tirajes cortos (menos de ~500):** impresión digital CMYK sobre microcorrugado. Los PDF ya traen los valores CMYK alternos de cada tinta directa.
- **Acabado opcional:** barniz mate o laminado mate soft-touch por fuera, que hace ver el Charcoal más profundo y evita que se raye.

## 2. Insertos (sin impresión, del mismo microcorrugado)
- `inserto-mug-plataforma.pdf`: una plataforma con un agujero de Ø 86 mm y una ranura para el asa. Tiene 4 patas de 45 mm que se doblan hacia abajo. El mug queda de pie y sujeto, sin tocar las paredes. **Confirma el diámetro con el mug real antes de pedir el troquel.**
- `inserto-gorra-base-y-puente.pdf`: una base con 2 ranuras y un puente de 34 × 300 mm. El puente se curva en arco y entra en las ranuras. Queda dentro de la copa y la sostiene para que no se aplaste. La visera va hacia el frente.
- `carton-forma-gorra-23x11cm.pdf`: el **cartón de forma de la gorra**, que va por dentro de la copa delantera.
  - Material: cartulina de 300–350 g, impresa en CMYK por la cara visible. Lleva fondo Charcoal, el logo en la mitad izquierda, y «HAZLO TUYO» con la regla lima y «MADE WITH INTENTION» en la mitad derecha. No hay nada sobre el doblez.
  - Medidas: 230 × 110 mm, con 3 mm de sangrado. El borde de abajo hace un arco con 18 mm de flecha y la cumbre es una media elipse de 115 × 80.
  - Corte: lleva un doblez al centro y 2 ranuras de alivio de 1 × 8 mm.
  - Capas: «Arte» y «Troquel y doblez», en las tintas Troquel-Corte y Troquel-Doblez, que no se imprimen.
  - Es el mismo contorno que genera la app con el dieline `carton-gorra`. Previa: `previas/carton-forma-gorra.png`.
- `esquinero-cuadro-grosor-4cm.pdf`: un esquinero tipo bolsillo. Se piden 4 por caja.

## 3. Papel seda (común a todos)
- `papel-seda-50x70-tinta-charcoal-sobre-seda-blanca.pdf`: pliego de 50 × 70 cm a 1 tinta (tinta directa «TOCLEX Charcoal») sobre seda blanca.
- `papel-seda-50x70-tinta-blanca-sobre-seda-negra.pdf`: el mismo arte en tinta directa «Blanco opaco» para seda negra.
- `papel-seda-modulo-100x100mm.pdf` y `…-300ppp.png`: el módulo que se repite.
  - El módulo lleva el ícono, «HAZLO TUYO» y cuartos de cruz en las esquinas. Al repetirse forman las cruces de la retícula.
  - 5 × 7 módulos llenan el pliego exacto. Si la imprenta trabaja en bobina, se le entrega el módulo.
  - Las líneas miden al menos 0,35 mm y el texto 11,5 pt: la seda absorbe la tinta y no aguanta detalles finos.

## 4. Tarjetas (comunes a todos)
- `tarjetas/tarjeta-agradecimiento-10x15cm.pdf`: 10 × 15 cm, frente y reverso, CMYK, sangrado de 3 mm, marcas de corte. Va en vector, sin imágenes.
  - **Frente** (Charcoal): «Gracias por hacerlo tuyo.» y «MADE WITH INTENTION».
  - **Reverso** (papel claro):
    - «Para ____», para escribir a mano el nombre;
    - el mensaje: «Gracias por elegirnos. Preparamos tu pedido con intención y con cuidado, y nos alegra que por fin esté contigo. Ahora te toca a ti: úsalo, vívelo, hazlo tuyo. — Equipo TOCLEX»;
    - «Escanea el código: redes y WhatsApp»;
    - un QR a https://toclex.com/redes (la página de la tienda con las redes configuradas y el WhatsApp; si cambian las redes no hay que reimprimir), junto a una fila de íconos de Instagram, Facebook y WhatsApp y el texto «toclex.com/redes». Se verificó que el QR se lee.
- `tarjetas/tarjeta-cuidados-9x5_5cm.pdf`: 9 × 5,5 cm (tamaño tarjeta de presentación), frente y reverso.
  - **Frente:** 4 pictogramas propios: lavar al revés, agua fría y ciclo suave, sin secadora o en baja, no planchar el estampado.
  - **Reverso:** esperar 24 h antes del primer lavado, sin blanqueador, secar a la sombra, y si hay que planchar, al revés y en baja.
  - Va aparte para que se pueda meter en cualquier pedido, aunque no lleve tarjeta de agradecimiento.
- **Papel:** cartulina de 350 g sin estucar, **blanco natural / hueso**. El fondo claro no lleva tinta: el tono cálido lo da el papel y se acerca al Off-White.
- **Acabado opcional del frente:** laminado mate.

## 5. Stickers (comunes a todos)
Cada PDF lleva el contorno de corte en la tinta directa **«CutContour»** (magenta, sobreimpresión, no se imprime) y 3 mm de sangrado.

| Archivo | Medida | Uso |
|---|---|---|
| `sticker-sello-redondo-50mm.pdf` | Ø 50 mm | Cierra el papel seda. Lleva «HAZLO TUYO · MADE WITH INTENTION» alrededor |
| `sticker-icono-troquelado.pdf` | 46 × 38 mm | El ícono troquelado a su forma, con borde de 3 mm. Va en vinilo blanco |
| `sticker-hecho-para-ti-70x30.pdf` | 70 × 30 mm | Para pedidos personalizados (encima del papel seda o en la tarjeta) |
| `sticker-sello-de-caja-30x80.pdf` | 30 × 80 mm | Se pega en el frente cruzando el borde de la tapa. La línea fina marca el doblez |
| `sticker-fragil-70x30.pdf` | 70 × 30 mm | En el frente de la caja del mug y del cuadro |

Material: vinilo blanco o papel adhesivo blanco con laminado mate. El corte es kiss-cut en plancha o troquelado individual.

## 6. Orden de armado del paquete
1. **Caja:** armar el mailer de la medida del producto (con el inserto si es gorra, mug o cuadro).
2. **Papel seda:** poner un pliego abierto sobre la caja, dejando que sobre por los lados.
3. **Prenda:** doblada, con el estampado hacia arriba (también el producto, en su inserto).
4. **Tarjetas:** la de agradecimiento con el nombre escrito a mano y la de cuidados, encima de la prenda o del producto.
5. **Sticker:** cerrar el papel seda con el sello redondo. Cerrar la caja y pegar el sello de caja en el frente (y el de Frágil si es mug o cuadro).

## 7. Qué pedirle a la imprenta
Mandar todo el contenido de `cajas/`, `papel-seda/`, `tarjetas/` y `stickers/`, y pedir una prueba física de color de la caja antes del tiraje.

Texto para cotizar:

> Hola, quiero cotizar empaque para mi marca de ropa:
> 1) Caja mailer autoarmable tipo FEFCO 0427 en microcorrugado flauta E, blanco/blanco, impresa por fuera y por dentro a 2 tintas (Charcoal y lima) con barniz mate. Es el mismo diseño en 6 medidas internas: 30×23×6, 35×27×10, 28×21×14, 13,5×10×12, 42×32×5,2 y 32×26×3 cm. Adjunto los PDF a escala real con el troquel en capas. ¿Precio por 100, 300 y 500 de cada medida y costo del troquel?
> 2) Insertos sin impresión en el mismo cartón: plataforma para mug, base y puente para gorra y esquineros para cuadro (troqueles adjuntos).
> 3) Papel seda de 50×70 cm impreso a 1 tinta: Charcoal sobre seda blanca (y opcional blanco opaco sobre seda negra). ¿Precio por 500 y 1.000 pliegos?
> 4) Tarjetas de 10×15 cm y de 9×5,5 cm, impresas por ambas caras en CMYK, en cartulina de 350 g sin estucar blanco natural (opcional laminado mate en el frente). ¿Precio por 500 y 1.000 de cada una?
> 5) Stickers en vinilo blanco con laminado mate y corte a la forma (CutContour): redondo de Ø 5 cm, ícono troquelado de 4,6×3,8 cm, 7×3 cm (2 diseños) y 3×8 cm. ¿Precio por 500 y 1.000 de cada uno?

## 8. Vistas previas (`previas/`)
- `caja-01-prendas.png` … `caja-06-tote.png`: cada tamaño abierto y cerrado. Es un render 3D hecho con CSS en Chrome usando las caras reales del PDF.
- `familia-cajas.png`: las 6 cajas cerradas, a escala real entre ellas.
- `papel-seda.png`, `tarjetas.png` y `stickers.png`.
- `kit-empaque-v2.jpg`: la hoja general, con la familia, cada tamaño abierto y las piezas comunes.

## 9. Cómo regenerar
Requiere Python con `reportlab`, `pymupdf`, `shapely`, `qrcode`, `fonttools` y `Pillow`, además de Google Chrome.

```bash
cd D:/laragon/www/project-marketplace/recursos/marca/empaque/plantillas
python build_empaque.py                       # todo: cajas, insertos, seda, tarjetas, stickers y previas
python build_empaque.py --cuadro 50x70x3      # con la medida real del cuadro (cm: ancho x alto x grosor)
python build_empaque.py --sin-previas         # solo los PDF
python mailer.py --largo 300 --ancho 230 --alto 70 --tipo prendas --nombre caja-prueba   # un mailer suelto de cualquier medida
```

| Script | Qué hace |
|---|---|
| `mailer.py` | El molde único: geometría paramétrica del troquel a partir de la medida interna (en mm), con el arte exterior e interior proporcional |
| `troqueles.py` | Insertos del mug y de la gorra, y esquineros del cuadro (paramétricos) |
| `piezas.py` | Papel seda y stickers |
| `tarjetas.py` | Tarjeta de agradecimiento, tarjeta de cuidados y QR |
| `previas.py` | Renders y hoja general |
| `comun.py` | Paleta (CMYK, tintas directas y RGB para las previas), lectura de los SVG oficiales, textos, sangrado, TrimBox/BleedBox y capas |
| `fonts/` | Inter e Inter Display en instancias estáticas, sacadas de la Inter variable del repo (licencia OFL incluida) |

## Pendiente
- **Medida real de los cuadros.** La caja 05 es un ejemplo para un cuadro de 30 × 40 × 4 cm. Se regenera con `--cuadro`.
- **Diámetro real del mug** y **medida de la gorra** con producto en mano, antes de mandar a hacer los troqueles.
- La **imprenta y el troquelador** ajustan las compensaciones por espesor del cartón que usen. Los PDF usan t = 1,5 mm.
- Los **Pantone** son aproximados: hay que confirmarlos con prueba física.
