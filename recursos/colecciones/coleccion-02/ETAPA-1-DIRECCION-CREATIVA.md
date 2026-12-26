# COLECCIÓN 02 — NO GRAVITY · Etapa 1: Dirección creativa · v2

Estado: **PROPUESTA del director (2026-12-24)**. Nada está aprobado; las 12 piezas están en **Propuesta**.
Sustituye a `ETAPA-1-DIRECCION-CREATIVA-v1.md`, que queda como histórico, igual que los pilotos `prompts-piloto/*-v1-directo.txt`.
Herramienta: **ElevenLabs → Image & Video**, con el modelo **GPT Image 2.6 Sunburst** (el mismo de la 01), en 16:9, 2K, calidad High y 1 imagen.

## Qué cambia respecto a la v1 (por el comentario del dueño)
1. **Ya no hay personaje fijo.** Cada pieza tiene su propio protagonista: un alien, una taza, un cohete, un robot, una ciudad, una luna, un perro, una mano. El astronauta deja de ser el hilo.
2. **Cada pieza tiene su composición.** Cambian el encuadre (plano general, primer plano, bodegón, vertical, panorámica), la escala, la tipografía y la relación entre texto e imagen.
3. **La prenda no lleva "COLLECTION", ni número de colección, ni `NN / 12`.** La numeración vive solo en los nombres de archivo.

---

## 1. Nombre e idea central
**NO GRAVITY** (el nombre es de uso interno y de tienda; no va impreso como etiqueta de serie).

**Idea:** son 12 portadas de una biblioteca imaginaria de ciencia ficción de los 70. Cada una cuenta una historia corta distinta en la que algo cotidiano se vuelve cósmico: el tinto, la siesta, el bus, el fútbol, el patio de la casa. Ninguna se parece a la otra, pero todas parecen salidas de la misma editorial.

Frase de tienda y redes: **"Acá arriba nada pesa."**

**Qué las une** (la editorial):
- la técnica de ilustración;
- el sombreado tallado;
- la paleta de la colección;
- el humor con ternura;
- el tamaño de la mancha en la espalda.

**Qué las separa** (cada libro): el protagonista, el encuadre, la tipografía, el par de colores de acento y el mensaje.

---

## 2. Estilo común (la "editorial")
- **Técnica:** ilustración de portada de ciencia ficción de los 70. Formas planas, contornos firmes en crema y volumen hecho con **líneas paralelas talladas sólidas**, como un grabado en madera. **Nunca semitono.**
- **Composición abierta:** sin marco ni rectángulo; la escena se recorta sola sobre la tela negra.
- **Texto mínimo:** un título y, como mucho, una frase corta. Nada más en la prenda.
- **DTF:**
  - 3 tintas planas por pieza;
  - líneas ≥ 1,2 mm y detalles ≥ 2,8 mm al tamaño adulto;
  - estrellas geométricas de ≥ 3 mm, nunca polvo fino;
  - sin degradados ni resplandor;
  - ninguna masa sólida mayor de ≈ 10 × 10 cm sin cortar.

  Ver `../constructed-spirits/GUIA-DTF.md`.
- **Figuras:** cuando hay una persona, es unisex (silueta, de espaldas, con ropa holgada o casco). Las criaturas no tienen rasgos de género.
- **Manga izquierda:** Icon Mark oficial desde `web/public/brand/`, de 6–7 cm. Nunca lo dibuja la IA.

## 3. Paleta de la colección
La tela es negra y el crema va siempre. Cada pieza suma **2 acentos** de esta lista, así que lleva 3 tintas en total.

| Tinta | Hex | Carácter |
|---|---|---|
| Crema (fija) | `#F4EEDF` | contornos, luces y texto |
| Mandarina | `#F07A2B` | calor, fuego, café, motores |
| Violeta eléctrico | `#7A5CFF` | noche, planetas, sombras de color |
| Amarillo sol | `#F6C445` | luz artificial, faroles, estrellas cercanas |
| Teal espacial | `#2EC4B6` | criaturas, agua, máquinas |

- El texto pequeño va siempre en crema, nunca en violeta: sobre negro le falta contraste.
- En prenda clara (Etapa 2), el crema pasa a Charcoal.

## 4. Tipografía: 4 familias que se turnan (la marca sigue en Inter)
Cada pieza usa **una sola** familia para el título, según su historia. Así varía, pero no se desordena.

| Familia | Fuente de producción (OFL) | Para qué historias |
|---|---|---|
| A · Redondeada retro | Righteous | humor y juego |
| B · Extendida técnica | Michroma | máquinas, señales, ciudad |
| C · Serif suave de los 70 | Fraunces Black (Soft) | calidez, rituales, ternura |
| D · Stencil | Big Shoulders Stencil | cohetes, viajes, carga |

- Frase secundaria: Space Mono Bold, en mayúsculas de ≥ 5,5 mm.
- La IA hace la maqueta y en producción el texto se recompone en vector.

---

## 5. Las 12 piezas

| Archivo | Pieza | Protagonista | Frase | Idea (mensaje) | Encuadre · tipografía · acentos |
|---|---|---|---|---|---|
| 01 | **LET IT FLOAT** | Una mano abierta | LET IT FLOAT | **Soltar.** De una mano que se abre suben un yunque, una cadena y un ladrillo, que se van volviendo planetas pequeños: lo que pesa, arriba flota. | Vertical ascendente; el título sube en diagonal con los objetos · A · mandarina + violeta |
| 02 | **SPACE SIESTA** | La Luna en persona | DO NOT DISTURB | **Descanso.** Una luna creciente con los ojos cerrados duerme en una hamaca colgada entre dos estrellas. | Panorámica horizontal; el título cuelga de la curva de la hamaca · C · amarillo + violeta |
| 03 | **FROM HERE** | Un cohete retro y un pueblo caribeño | TO EVERYWHERE | **Ambición con raíz.** Un cohete despega del patio de una casa de techo de zinc, entre palmas, y el humo cubre los tejados. | Vertical alta; el título va pintado en el costado del cohete · D · violeta + amarillo |
| 04 | **FLOATING TOWN** | Una ciudad sobre una roca flotante | BUILD YOUR OWN WORLD | **Crear tu propio mundo.** Un pueblo entero sobre una isla de roca que flota en el espacio, con cascadas que caen al vacío. | Plano general centrado; el título va en cinta curva bajo la isla · B · teal + amarillo |
| 05 | **THE VISITOR** | Un alien pequeño | NOT FROM AROUND HERE | **Ser distinto está bien.** Un alien con maleta espera en una parada de bus de noche; su platillo está mal parqueado en el andén. | Escena de calle a ras de suelo; el título es el letrero de la parada · B · teal + amarillo |
| 06 | **LONG DISTANCE** *(ilustración v2, 2026-12-24: el dueño no quiso la de la azotea)* | Dos planetas diminutos con una casita cada uno | STILL CONNECTED | **Familia lejos.** Dos casitas, cada una en su propio planeta, unidas a través del vacío por una guirnalda de bombillos encendidos. | Diagonal amplia de planeta a planeta; el título cuelga bajo la curva de la guirnalda · C · violeta + teal |
| 07 | **GOLAZO** | Un guayo retro y un planeta | FROM ANOTHER PLANET | **Pasión.** Primer plano de un guayo que patea un planeta con anillos, y el planeta rompe la última O. | Primer plano extremo, recortado; el título se rompe · A · mandarina + teal |
| 08 | **STAR FISHER** | Un pescador en cayuco (silueta unisex con sombrero) | CATCH YOUR OWN STAR | **Paciencia con los sueños.** En un mar en calma, alguien lanza la atarraya al cielo y recoge estrellas. | Horizonte bajo y cielo enorme; el título queda reflejado en el agua · C · amarillo + teal |
| 09 | **RIDE THE RING** | Un robot de lata | FALL. GET UP. RIDE. | **Persistir.** Un robot de juguete patina el anillo de un planeta, con un remiendo de curita en la rodilla. | Circular; el título sigue la curva del anillo · A · teal + mandarina |
| 10 | **TINTO** | Un pocillo de café | FUEL FOR DREAMS | **El ritual propio.** El vapor de un pocillo de tinto se enrosca en una galaxia espiral con planetas. | Bodegón centrado; el título sigue la elipse del plato · C · mandarina + violeta |
| 11 | **MADE IT WORK** | Un satélite remendado | DUCT TAPE ENGINEERING | **Ingenio, el rebusque.** Un satélite viejo arreglado con cinta, alambre y una chancleta de contrapeso, que vuelve a dar señal. | Lámina técnica despiezada (sin cotas ni textos extra) · B · teal + mandarina |
| 12 | **WINDOWS DOWN** | Un perro en un carro volador | ENJOY THE RIDE | **Disfrutar el ahora.** Un perro con casco de burbuja saca la cabeza por la ventana de un carro retro que vuela entre planetas, con las orejas al viento. | Diagonal de velocidad, en vista lateral · D · mandarina + amarillo |

Hay 12 protagonistas distintos (2 personas en silueta unisex, 1 criatura, 1 animal, 1 astro, 4 objetos o máquinas y 3 lugares) y 12 encuadres distintos. Ningún mensaje se repite, ni entre ellas ni con la Collection 01.

---

## 6. Pecho y gorra
Cada pieza tiene su propio emblema de pecho de 9–10 cm, con como máximo 2 elementos: el objeto clave de la escena y el título corto. **Sin números.** El formato también varía según la pieza (círculo, objeto suelto o letrero). La gorra lleva solo el objeto, a 5,5 cm.

## 7. Orden de lanzamiento (6 + 6)
- **Tanda 1:** 05 THE VISITOR, 10 TINTO, 03 FROM HERE, 07 GOLAZO, 12 WINDOWS DOWN y 06 LONG DISTANCE.
- **Tanda 2:** 01 LET IT FLOAT, 02 SPACE SIESTA, 04 FLOATING TOWN, 08 STAR FISHER, 09 RIDE THE RING y 11 MADE IT WORK.

## 8. Pilotos v2 (elegidos para que se note la variedad)
| Piloto | Protagonista | Encuadre | Tipografía | Acentos |
|---|---|---|---|---|
| `prompts-piloto/05-the-visitor-v2-directo.txt` | Criatura | Escena de calle | B · extendida | teal + amarillo |
| `prompts-piloto/10-tinto-v2-directo.txt` | Objeto | Bodegón | C · serif suave | mandarina + violeta |
| `prompts-piloto/03-from-here-v2-directo.txt` | Máquina + lugar | Vertical alta | D · stencil | violeta + amarillo |

**Referencia:** los tres se generan **sin referencia**. Ninguna imagen anterior (ni la 01 ni los pilotos v1 del astronauta) debe arrastrar el estilo o el personaje. Cuando el dueño valide uno, ese pasa a ser la referencia de **técnica** para los demás, con la indicación de no copiar su protagonista ni su composición.
