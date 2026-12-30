# OVERSIZE · Plan de luz y método para la pose de frente en la esquina (29-dic-2026)

Estado: SIN AUTORIZAR. No se gastó ningún crédito (solo `estimate_only`).
Pedido del dueño que entra en este plan: «que se cuestione; si hay que acercar el encuadre, se acerca, pero que todo quede bien y perfecto».

## 1. Lo que cuestiono

**Por qué `frente-esquina-1k.jpg` y `frente-calle-1k.jpg` se ven pegadas** (medido en la imagen y no a ojo):

| Falla | Rechazadas (esquina / calle) | Frente A (se ve real) |
|---|---|---|
| Luz que no existe en el lugar | Caras con luz suave y pareja de softbox de estudio. En la escena solo hay un bombillo detrás y arriba de ellos, que no puede iluminarles la cara de frente. | Flash directo: explica la luz en la cara y el brillo de la piel. |
| Relación de brillo cara / pared de atrás | Cara RGB ≈156 contra la cortina que tienen detrás ≈60: la gente sale 2,6 veces más clara que la pared a un metro. Es imposible con una sola luz. | Cara ≈183 contra la cortina ≈135 (1,35): es la caída normal del flash. |
| Sombras | La pareja no deja ninguna sombra en la cortina ni en la acera, y el bombillo no les da luz de arriba en la cabeza ni en los hombros. | Sombra dura del flash en la persiana detrás de Joel y luz de arriba en el pelo. |
| Contacto | Nadie toca nada. Están en la calzada, delante del sardinel, como recortes. | Joel apoya el hombro en la persiana. |
| Escala y perspectiva | Se conservó el encuadre abierto del set, con la cortina entera, el sardinel y la acera. La pareja salió enorme contra una cortina de 3 m y parada en la calle, con un horizonte que no es el de la cámara. | Cámara cerca: detrás solo se ve un pedazo de persiana, a escala. |
| Color | Negros de la gente neutros y negros del fondo violetas (≈9, 7, 46). No les llega ni un filo violeta, aunque la calle violeta está al lado. | Mismo tinte en todo. |
| Grano y foco | La tela sale lisa, plástica (ruido 1,8). El fondo tiene textura pintada y está igual de nítido que la gente. | Grano parejo en piel, tela y metal (tela 4,6) y fondo que cae de foco. |
| Tela | La camiseta negra queda en RGB ≈20, aplastada: el diseño no se va a leer. | ≈40, con textura: se lee. |

**El método.** El set vacío como referencia no es el culpable por sí solo. Falló la combinación:
1. El prompt decía «keep the place… add only the two people». Eso le pide literalmente a la IA que pegue.
2. Pedía «light their faces evenly». Eso da luz de estudio.
3. Pedía «75 % del ancho» en 4:5 con dos personas lado a lado. Geométricamente eso obliga a abrir el plano: dos personas hombro con hombro miden unos 1,2 m, así que un cuadro 4:5 a 75 % mide unos 1,6 × 2,0 m, de la cabeza a los pies. Por eso las dos abrieron hasta las rodillas aunque se pidió medio muslo, y la IA conservó el set entero como telón.
4. Hay un límite físico: el set es un plano general tomado de lejos y con luz de ambiente. Un plano cercano con flash pide que el lugar se vuelva a fotografiar, no que se use de telón. El set de 2K ni siquiera tiene resolución para hacer de fondo cercano: para el plano medio hay que ampliar la cortina más de 2 veces.

**El encargo y lo que pidió el dueño.**
- «Luz blanca» está bien para la prenda, pero aplicada a toda la escena le quita la noche. La solución de fotógrafo es separar: luz blanca sobre la gente (flash) y el color en el fondo (violeta en la calle y bombillo blanco frío).
- La corrección del set a luz blanca en local sirve como referencia de arquitectura, pero la luz final la tiene que poner el prompt.
- Pasar la prueba ámbar (`XHLtGtunfn59emSWUWri`) como quinta referencia mete naranja y cuesta 153 más: no va.
- La hoja del panel de la camiseta es 3,4:1 y fue la última referencia. La guía dice que el modelo puede tomar el formato de la última imagen. Igual salió en 4:5 porque se fija `aspect_ratio`, pero se deja el set de primera y se escribe «Do not change the 4:5 aspect ratio».

**Lo que hice yo (y otros agentes).**
- Se generó una pose antes de tener la lista y el presupuesto total (paso 0), y antes de probar la integración en local.
- El primer prompt de la esquina copió el de Frente A, pero le quitó justo lo que lo hacía real (el «documentary», el flash directo y el grano) y le agregó «evenly».

## 2. Plan de luz (como una sesión real de noche)

| Luz | Dónde | Color | Dureza | Qué hace |
|---|---|---|---|---|
| 1. Flash principal | En la cámara, un poco arriba y a la izquierda del lente | Blanco neutro, 5600 K | Dura | Es la luz más fuerte sobre la gente. Cara, brazos y el frente de las camisetas en blanco limpio, con brillo natural en la frente y los pómulos. La camiseta negra queda en carbón con textura (RGB ≈35–45), nunca aplastada. |
| 2. Bombillo práctico | Bajo el alero, arriba y detrás de la pareja | Blanco frío, ~4500 K | Puntual | Da un filo fino de luz de arriba en la cabeza, el fade de Joel, las trenzas de Keila y los hombros, y una mancha de luz en la parte alta de la cortina. |
| 3. Violeta | La calle lateral a la izquierda (una tienda violeta lejos, fuera de cuadro) | Violeta profundo | Suave por la distancia | Pinta el fondo izquierdo, el lado izquierdo del poste y un filo delgado en el borde exterior izquierdo de quien está a la izquierda. Nunca en la cara ni en el frente de la camiseta. |
| Ambiente | Obturador arrastrado (~1/15 s) | Noche violeta azulada | — | Los negros de todo el cuadro con el mismo tinte. |

- **Sombras:** cada uno deja en la cortina una sombra dura del flash, corrida abajo y a la derecha, y las estrías de la cortina doblan esa línea. La acera no sale en el cuadro. Si saliera, el bombillo dejaría una sombra corta y suave hacia la cámara, con contacto oscuro bajo los zapatos.
- **Caída:** la cortina queda un poco más oscura que la gente, las esquinas del muro más oscuras y la calle violeta solo con su propia luz.
- **Prenda legible:** solo el flash blanco toca el pecho y el ruedo, y la zona del frente (abajo a la izquierda, 10 cm sobre el ruedo) queda sin color ni sombras de manos.
- **Cámara:** 35 mm a f/5,6 y a la altura del pecho, a unos 1,8 m, casi de frente a la cortina. ISO 800 con grano parejo en todo el cuadro.

## 3. Encuadre (cuestionado)

- El plano «de la cabeza a medio muslo con dos personas a 75 % del ancho en 4:5» no existe: la IA lo resuelve abriendo el plano.
- Elijo un **plano medio: de un poco arriba de las cabezas al muslo alto, un palmo bajo el ruedo**. Muestra la silueta oversize completa (hombro caído, largo de manga, ruedo) y la zona del frente con margen.
- No se ven el piso ni los pies, así que no hay sombra de contacto que se pueda equivocar. La integración con el lugar la dan la sombra del flash en la cortina, el filo del bombillo y el violeta.
- Para que quepa, Keila da un paso adelante y su hombro se monta un poco sobre el brazo de Joel. Así los dos ocupan unos 0,95 m y llenan el 85 % del ancho. El cruce va del lado contrario a la zona del estampado de cada uno: la de Joel queda a la izquierda de la foto, libre, y Keila está adelante.
- **Cómo hacer que la IA lo respete:**
  - se describe con marcas y no con porcentajes sueltos: ruedo al 72 % del alto, borde de abajo sobre el muslo alto, «sin rodillas, ni pies, ni piso», «detrás solo la cortina, el muro y el alero»;
  - la distancia y el lente son coherentes con ese corte (35 mm a 1,8 m = unos 1,2 m de ancho de cuadro);
  - se genera directamente en 4:5 2K, que ya es el corte final, y de ahí sale el 9:16 recortando;
  - si aun así abre un poco, se acepta recortar hasta un 8 % en local (queda ≥1670 px de ancho). Más que eso no: se rehace con cotización.
- Los planos cerrados de un modelo (detalle del frente, 9:16 individual) salen de recortes o de su propia toma, no de pedirle a una foto de pareja que sea un primer plano.

## 4. Métodos comparados

| Camino | Integración | Mismo lugar en espalda, portada 16:9 y mockups | Riesgo | Costo 2K |
|---|---|---|---|---|
| A. Sin set, describiendo la esquina (como Frente A) | Muy buena (probado) | Débil: cada foto sale en una esquina distinta, como pasó con Frente A | Lugar inconsistente | 764 (3 ref.) |
| **B. Set como referencia SOLO de arquitectura, con la luz física descrita, la cámara acercada y la prohibición explícita de usarlo de telón** | Buena si el prompt manda la luz y el encuadre | Fuerte: misma cortina, poste y calle violeta | Que vuelva a pegar: se mitiga con el prompt v2 y con la revisión | **916 (4 ref.)** |
| C. Editar Frente A (cambiar su fondo por la esquina) | Buena en la gente (ya está con flash) | Media: la cámara de Frente A mira de lado a la acera y la esquina se ve de frente, así que la IA tendría que inventar la geometría | Repite pose y ángulo, y sigue sin violeta en el lugar | ≈611 (2 ref.) |
| D. Composición local (recorte de Frente A + set) | Media: maqueta útil, no final (Joel pierde el apoyo y la cortina queda ampliada) | Total | Se nota en grande | 0 |
| E. Generar primero una «foto maestra» con B y usarla, en vez del set vacío, como referencia de lugar para la espalda y la portada | Muy buena: la referencia ya trae la luz de flash y la escala | Fuerte | Ninguno extra | Igual que B |

**Elijo B + E:** es el único camino que deja a la pareja dentro de la esquina exacta que eligió el dueño y, a la vez, deja una foto con la luz ya resuelta que sirve de referencia para la espalda, la portada y los mockups. La falla venía del prompt (pegar, luz pareja, encuadre imposible), no de la referencia. Si B vuelve a pegar, el plan de respaldo es A con la esquina descrita al detalle, sin otro intento de B.

## 5. Prompt listo

`prompts/pose-frente-esquina-nb3-2k-v2.txt`. Referencias en este orden:
1. set esquina luz blanca `uUVn6LyNnHMPqCz4ZlhR`;
2. hoja de Keila `0vXoVnGRBExM26Vy9Ud5`;
3. hoja de Joel `3A2DE4GYFNrACaaVfVno`;
4. panel de la camiseta `lvvDbl8d4ITbQPsluQ29`.

Flujo `tEBEFufNyegUXbHQdzrx`, `gemini-nano-banana-3`, `{"aspect_ratio":"4:5","resolution":"2K"}`.

**Costo medido con `estimate_only`** (29-dic-2026), todo a precio completo porque el descuento del MCP para imágenes está agotado (`image_left` 0 de 50; quedan 2 de 10 videos):

| Opción | Créditos |
|---|---|
| **B, 2K, 4 referencias (recomendada)** | **916,27** |
| B, 1K, 4 referencias | 610,85 (+153 al ampliar a 2K = 764) |
| A, 2K, 3 referencias (sin set) | 763,56 |
| C, 2K, 2 referencias | 610,85 |

Recomiendo la 2K directa (916). La 1K ampliada sale 152 créditos más barata, pero la ampliación suaviza la textura de la tela, que es justo lo que hace leer el estampado.

Las cotizaciones dejaron en el lienzo del flujo cuatro nodos sin ejecutar (`YXbaEQwlTxFr9N1NAhn1`, `FWtHn7zPrwtJu9yODTbw`, `qnQdZbljLPJGbNeDucS7`, `A30cz5BF3ARw8DIGjkPU`). No cobran y se pueden borrar. Para la generación real conviene usar `YXbaEQwlTxFr9N1NAhn1`, que es el de 2K con las 4 referencias.

## 6. Lista de revisión antes de mostrarla (la aplico yo, a tamaño grande y con zoom)

1. **¿Sesión real o pegados?**
   - sombra dura del flash en la cortina detrás de cada uno;
   - filo del bombillo arriba en la cabeza y los hombros;
   - el brillo de la cortina cerca de ellos queda entre 0,6 y 0,9 del de la cara (se mide en RGB);
   - Joel toca la cortina;
   - sin halo ni borde recortado alrededor de los cuerpos (zoom al 200 % en el pelo y las trenzas).
2. **Escala:** la cortina es más alta que ellos, el alero y el bombillo quedan arriba y no se ve piso.
3. **Color:**
   - violeta solo en el fondo izquierdo y en el filo;
   - caras y frente de las camisetas neutros (se mide: R≈G≈B en la tela);
   - los negros de la gente y del fondo con el mismo tinte.
4. **Grano y foco:** el mismo grano en piel, tela y metal; la gente nítida y la calle violeta algo desenfocada.
5. **Prenda:**
   - negra en RGB 30–50 con textura;
   - igual a la del proveedor: hombro caído, a ella suelta con la manga al codo, a él cuadrada con la manga sobre el codo;
   - sin logo, etiqueta ni texto.
6. **Zona del frente libre** en los dos (abajo a la izquierda de cada persona en la foto, 10 cm sobre el ruedo): sin manos, brazos, pliegue fuerte ni la otra persona. Se marca con la cuadrícula.
7. **Encuadre:** el ruedo cerca del 72 % del alto, sin rodillas ni pies, la pareja al 80–90 % del ancho y espacio arriba para el 9:16.
8. **Caras:** iguales a las hojas. Joel sin tatuajes.
9. **A 360 px de ancho:** se leen la prenda y las caras.
10. Si falla una de estas, no se muestra como terminada: se reporta y se propone la corrección con su costo.

## 7. Hecho en local, sin créditos

- `fotos/maqueta-luz-esquina.jpg`: la meta de luz para ver antes de gastar. Es la pareja de Frente A dentro de la esquina, con el plano medio, la caída del flash, la sombra dura en la cortina, el filo del bombillo, el violeta solo a la izquierda, los negros igualados, el fondo desenfocado y el grano parejo. Es una maqueta, no la foto final: Joel pierde el apoyo en la cortina y la cortina está ampliada.
- `fotos/comparativo-integracion-esquina.jpg`: la rechazada, Frente A y la maqueta, lado a lado.
- La herramienta es `recursos/colecciones/herramientas-fotos/maqueta_luz.py` (usa rembg, así que se corre con `python` sin `-I`). Uso: `python maqueta_luz.py pose.jpg set.jpg salida.jpg [mascara.png]`. Sirve para las previas de sets de las próximas colecciones.

## 8. Resultado (29-dic-2026, autorizado: 1 foto 2K, tope 920)

- Generación `cwrV34JJf7ztSoLgGwkr` (nodo `PkjqtiuQIYoqKF406q6E`): 916 créditos a precio completo, sin descuento. Saldo después: 3.003 de 40.000.
- Antes de lanzarla corregí un error del prompt v2: el hombro de Keila que se cruza con Joel es el derecho, no el izquierdo.
- Archivos:
  - `frente-esquina-2k-v2.jpg`: la original, 1817×2272;
  - `frente-esquina-2k-v2-final.jpg`: recorte del 8 % (1672×2090) con los negros de la tela subidos en local;
  - `frente-esquina-2k-v2-9x16.jpg`: borrador del 9:16; corta la manga de Joel y el brazo de Keila, así que no es final.
- Revisión, con medidas:
  1. **Integración: pasa.** Hay sombra dura del flash en la cortina detrás de cada uno (26 contra 129 de la cortina iluminada). La cortina junto a Keila (129) queda en 0,67 del brillo de la frente de Joel (192): es la caída de un flash. El bombillo da luz de arriba en la cabeza. Bordes limpios, sin halo (revisado al 200 %). Joel NO se apoya en la cortina: está parado delante del muro.
  2. **Escala: pasa.** La cortina es más alta que ellos y el bombillo queda arriba. El piso se ve en el 14–17 % del alto en la original y en el ≈11 % en la final.
  3. **Color: pasa a medias.** El violeta queda solo en la calle de la izquierda (42, 26, 49). Las caras y la tela son neutras. Falta el filo violeta en el borde de Joel (24, 17, 23).
  4. **Grano y foco: pasa.** Hay grano en la tela (3,4) y la calle está fuera de foco.
  5. **Prenda: pasa.** Tela original en 22–30, oscura, con un leve tinte azul. Corregida en local a 32–38, casi neutra. Silueta oversize correcta: a él cuadrada, a ella suelta con la manga casi al codo. Sin logos.
  6. **Zona del frente: libre en los dos.** Joel x 280–460 / y 1600–1790; Keila x 920–1120 / y 1720–1940 (en la original). El brazo levantado de Keila queda a la altura del pecho.
  7. **Encuadre: pasa a medias.** La IA volvió a abrir el plano: el ruedo quedó al 80 % (Joel) y al 86 % (Keila), no al 72 %, y se ve piso. Con el recorte del 8 % quedan al 82 % y al 89 %, y la pareja ocupa el 86 % del ancho.
  8. **Caras: iguales a las hojas.** Joel sin tatuajes.
  9. **A 360 px:** se leen la prenda y las caras.
