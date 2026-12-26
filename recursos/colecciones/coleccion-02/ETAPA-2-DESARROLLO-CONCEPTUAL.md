# COLECCIÓN 02 — NO GRAVITY · Etapa 2: Desarrollo conceptual

**Estado:**
- **Dirección:** aprobada por el dueño el 2026-12-24, después de generar los 3 pilotos ("sí, me parece bien la colección").
- **Pilotos 03, 05 y 10:** **En revisión**. El 03 se corrige en la v3 porque la espalda salía cortada; los pechos de los tres los aprueba el dueño y no cambian.
- **Las otras 9 piezas:** **Propuesta**.

Base: `ETAPA-1-DIRECCION-CREATIVA.md` (v2).
Prompts vigentes: `prompts/` (12 archivos). `prompts-piloto/` queda como histórico (v1 astronauta y v2).

## 0. Cambios respecto a la Etapa 1
1. **Regla nueva de silueta cerrada en la espalda**, a pedido del dueño: el diseño de espalda es una silueta completa, como un sticker troquelado. Las nubes cierran en volutas, el suelo termina en una islita con borde propio y el agua en crestas, y nada termina en un corte recto. Va en el bloque `SILHOUETTE RULES` de los 12 prompts y se refuerza en `DO NOT INCLUDE`. **El pecho no se toca.**
2. **Reparto de colores ajustado** para que ningún par de acentos se repita con la misma tipografía. Cada uno de los 6 pares sale exactamente 2 veces:
   - 04 pasa a violeta + teal;
   - 06 pasa a violeta + teal;
   - 09 pasa a mandarina + amarillo.
3. **07 GOLAZO:** el guayo va solo, como personaje y sin pierna. Una pierna recortada rompería la regla de silueta.
4. **01 LET IT FLOAT:** la mano sale de una nube pequeña que le cierra la muñeca, por el mismo motivo.

---

## 1. Reglas comunes (valen para las 12 fichas)

### Aplicación por prenda y talla
| Prenda | Espalda | Pecho | Manga izquierda |
|---|---|---|---|
| Camiseta adulto M (~180 GSM, tipo G5000) | 30 cm de ancho, centrada, a 8–10 cm bajo el cuello | emblema de 9–10 cm en el pecho izquierdo, o centrado arriba | Icon Mark oficial de 6–7 cm |
| Suéter y buzo adulto | 28–30 cm; en el buzo, bajada para que no la tape la capucha (la medida exacta se toma en la Etapa 4) | 9–10 cm | Icon Mark de 6–7 cm |
| Infantil 14 / 12 | 25 / 22 cm, el mismo arte sin cambios (el texto es corto) | 8 cm | Icon Mark de 5 cm |
| Gorra | — | solo el objeto del pecho, sin texto, a 5,5 cm | — |

El Icon Mark sale siempre del archivo de `web/public/brand/` y nunca de la IA.

### Colores
- **Prenda oscura (maestro):** la tela es negra y las tintas son crema `#F4EEDF` más los 2 acentos de la pieza.
- **Prenda clara (variante):** el crema pasa a Charcoal `#1D1D1D` y los acentos se mantienen.
  - El **amarillo sol** sobre tela clara tiene poco contraste (≈ 1,6:1), así que solo se usa en masas sólidas de ≥ 5 mm y nunca en texto.
  - La variante se genera con el mismo prompt cambiando "on black" por "on cream". **Invertir el archivo no sirve.**

### DTF
- 3 tintas planas con alfa binaria, PNG RGBA a 300 ppp (30 cm = 3543 px) y 0 píxeles semitransparentes. La limpieza se hace con `../constructed-spirits/tools/preparar_dtf.py` (sin `--trama`: esta colección no lleva semitono).
- Mínimos al tamaño adulto:
  - línea de 1,2 mm;
  - hueco de tela de 1,5 mm;
  - detalle suelto de 2,8 mm;
  - texto con mayúscula de 5,5 mm.
- Ninguna masa sólida mayor de ≈ 10 × 10 cm sin cortar.
- **Silueta cerrada en la espalda:** se revisa en cada imagen antes de limpiarla. Si algo sale cortado, se repite la imagen; no se arregla recortando.
- La IA solo entrega la maqueta. El texto se recompone en vector con la familia de la pieza (Righteous, Michroma, Fraunces o Big Shoulders Stencil) y la frase en Space Mono Bold.
- Antes de producir: prueba física de plancha y 3 lavados.

### Composición frontal y posterior (estructura fija)
- **Espalda:** la escena completa como silueta cerrada, con 2 textos: el título y una frase.
- **Pecho:** el objeto clave y el título, sin la escena completa ni números.
- El pecho y la espalda cuentan lo mismo a dos escalas: el pecho es el detalle y la espalda, la historia.

---

## 2. Fichas de las 12 piezas

### 01 · LET IT FLOAT · *Propuesta*
- **Concepto y significado:** soltar. Lo que te pesa allá abajo, acá arriba flota.
- **Inspiración:** las cargas cotidianas como objetos literales (yunque, cadena, ladrillo), al estilo de las portadas surrealistas de ciencia ficción.
- **Elementos:**
  - la mano que se abre: la decisión de soltar;
  - el yunque, la cadena y el ladrillo: el peso;
  - que se vuelvan planetas: lo que pesaba pasa a ser paisaje;
  - la nube: el cielo, donde todo es liviano.
- **Espalda:** vertical ascendente, con el título en diagonal subiendo junto a los objetos. Frase: WHAT WEIGHS DOWN THERE FLOATS UP HERE.
- **Pecho:** la mano con un yunque-planeta encima y LET IT FLOAT.
- **Tintas:** crema, mandarina y violeta · tipografía A.
- **DTF:** la cadena va con eslabones gruesos de ≥ 3 mm.

### 02 · SPACE SIESTA · *Propuesta*
- **Concepto y significado:** descansar también es parte del plan.
- **Inspiración:** la hamaca de San Jacinto y la siesta caribeña.
- **Elementos:**
  - la luna dormida: hasta lo que alumbra descansa;
  - la hamaca: lo local;
  - las dos estrellas como postes: el universo la sostiene;
  - el ronquido de estrellitas: humor.
- **Espalda:** panorámica, con el título bajo la curva de la hamaca. Frase: DO NOT DISTURB.
- **Pecho:** la luna en su hamaca y DO NOT DISTURB.
- **Tintas:** crema, amarillo y violeta · tipografía C.
- **DTF:** el tejido de la hamaca va en franjas de ≥ 2 mm, sin malla fina. En prenda clara, la luna amarilla es una masa sólida, así que funciona.

### 03 · FROM HERE · *En revisión (v3)*
- **Concepto y significado:** ambición con raíz. Se puede llegar a todas partes saliendo de un patio con techo de zinc.
- **Inspiración:** los pueblos de Sucre y la carrera espacial de los 70.
- **Elementos:**
  - el cohete: la meta;
  - las casas de zinc, las palmas y la ropa tendida: el origen;
  - la nube que abraza los techos: la casa acompaña la salida;
  - las ventanas encendidas: alguien te espera.
- **Espalda:** vertical alta, con el título en stencil en el costado del cohete y el pueblo sobre una islita cerrada. Frase: TO EVERYWHERE.
- **Pecho:** el de la v2, que aprobó el dueño: el cohete sobre un techo de zinc y FROM HERE.
- **Tintas:** crema, violeta y amarillo · tipografía D.
- **DTF:** la v3 cierra la nube en volutas y pone el suelo en una isla. Las acanaladuras del zinc van a ≥ 1,5 mm de separación.

### 04 · FLOATING TOWN · *Propuesta*
- **Concepto y significado:** crear tu propio mundo. Nadie te lo entrega hecho.
- **Inspiración:** las islas flotantes de las portadas de los 70 y los pueblos que se construyen a mano.
- **Elementos:**
  - la isla de roca: la base que tú eliges;
  - las casas y el tanque de agua: lo cotidiano;
  - las cascadas: lo que el mundo propio da;
  - las islitas con puentes: la comunidad.
- **Espalda:** plano general centrado, con el título en una cinta bajo la isla. Frase: BUILD YOUR OWN WORLD.
- **Pecho:** la isla pequeña con tres casas y FLOATING TOWN.
- **Tintas:** crema, violeta y teal · tipografía B.
- **DTF:** las cuerdas de los puentes van a ≥ 1,4 mm. En el maestro se limitan a 4 islitas para no saturar.

### 05 · THE VISITOR · *En revisión (v3)*
- **Concepto y significado:** ser distinto está bien. Todos fuimos "el de afuera" alguna vez.
- **Inspiración:** las paradas de bus de pueblo de noche y los extraterrestres amables del cine de los 70 (sin copiar ninguno).
- **Elementos:**
  - el alien con maleta: el recién llegado;
  - el platillo mal parqueado: el humor de no saber las reglas;
  - el farol: alguien lo ve;
  - el letrero: el título como parte de la calle.
- **Espalda:** escena sobre una islita de andén cerrada; el título es el letrero de la parada. Frase: NOT FROM AROUND HERE.
- **Pecho:** el de la v2: el letrero con el platillo y THE VISITOR.
- **Tintas:** crema, teal y amarillo · tipografía B.
- **DTF:** el cono de luz es una sola masa amarilla, partida por la sombra del alien.

### 06 · LONG DISTANCE · *Propuesta (ilustración v2)*
El concepto no cambia. La ilustración v1 (persona en una azotea con teléfono de latas) la descartó el dueño el 2026-12-24 y quedó en `prompts/_archivo/`.
- **Concepto y significado:** la familia lejos. La distancia no corta lo que une.
- **Inspiración:** la migración y los que tienen a alguien en otro país; las guirnaldas de bombillos que se cuelgan de casa a casa en las fiestas del pueblo.
- **Elementos:**
  - dos planetas diminutos, cada uno con una sola casa: dos hogares, dos mundos;
  - la guirnalda de bombillos tendida entre los dos techos: el vínculo que se enciende de los dos lados;
  - las ventanas encendidas en las dos casas: hay alguien en cada punta;
  - el vacío entre los planetas: la distancia real.
- **Espalda:** diagonal amplia de planeta a planeta (arriba a la izquierda y abajo a la derecha), con el título colgando bajo la curva de la guirnalda. Frase: STILL CONNECTED.
- **Pecho:** los dos planetitas con su casa, unidos por un tramo corto de guirnalda con 3 bombillos, y LONG DISTANCE.
- **Tintas:** crema, violeta y teal · tipografía C.
- **DTF:**
  - el cable de la guirnalda va a ≥ 1,8 mm y los bombillos, de ≥ 4 mm;
  - es la línea larga de la colección, así que la prueba física se hace con esta pieza.

### 07 · GOLAZO · *Propuesta*
- **Concepto y significado:** pasión. Hay cosas que se hacen con todo.
- **Inspiración:** el fútbol de barrio y los guayos de cuero de los 70.
- **Elementos:**
  - el guayo solo, como personaje: el gesto, sin el jugador;
  - el planeta-balón: lo enorme del momento;
  - la O rota: el gol que rompe;
  - el polvo lunar: la fuerza.
- **Espalda:** diagonal dinámica; el balón atraviesa la última O. Frase: FROM ANOTHER PLANET.
- **Pecho:** el balón-planeta con estelas y GOLAZO.
- **Tintas:** crema, mandarina y teal · tipografía A.
- **DTF:** las esquirlas de la O van a ≥ 3 mm. El guayo no lleva rayas ni logos de ninguna marca.

### 08 · STAR FISHER · *Propuesta*
- **Concepto y significado:** paciencia con los sueños: se lanzan y se recogen.
- **Inspiración:** los pescadores de atarraya de la Ciénaga y el Golfo de Morrosquillo.
- **Elementos:**
  - la atarraya al cielo: apuntar alto;
  - las estrellas en la red: lo que se logra;
  - el cayuco: el oficio;
  - el título reflejado: el sueño también se ve en el agua.
- **Espalda:** mar bajo cerrado en crestas, cielo enorme y el título reflejado. Frase: CATCH YOUR OWN STAR.
- **Pecho:** el cayuco con la red y tres estrellas, y STAR FISHER.
- **Tintas:** crema, teal y amarillo · tipografía C.
- **DTF:** la malla de la red es abierta, con hilos de ≥ 1,4 mm y celdas de ≥ 6 mm.

### 09 · RIDE THE RING · *Propuesta*
- **Concepto y significado:** persistir. Te caes, te levantas y sigues rodando.
- **Inspiración:** los robots de juguete de cuerda y la cultura del skate.
- **Elementos:**
  - el robot de lata: lo pequeño que no se rinde;
  - la curita y la abolladura: las caídas;
  - el anillo: el camino;
  - las marcas de derrape: el intento.
- **Espalda:** circular, con el título en la curva del anillo. Frase: FALL. GET UP. RIDE.
- **Pecho:** el robot en su tabla y RIDE THE RING.
- **Tintas:** crema, mandarina y amarillo · tipografía A.
- **DTF:** el anillo amarillo es una masa grande: se parte con bandas crema de ≥ 2 mm.

### 10 · TINTO · *En revisión (v3)*
- **Concepto y significado:** el ritual propio. El primer tinto es donde empiezan las ideas.
- **Inspiración:** el pocillo de peltre de la casa colombiana.
- **Elementos:**
  - el pocillo: lo cotidiano;
  - el vapor hecho galaxia: la imaginación que despierta;
  - la luna como terrón de azúcar: el humor.
- **Espalda:** bodegón con el título sobre la elipse del plato. Frase: FUEL FOR DREAMS.
- **Pecho:** el de la v2: el pocillo con su espiral y TINTO.
- **Tintas:** crema, mandarina y violeta · tipografía C.
- **DTF:** en la v3 los brazos de la galaxia cierran en volutas. La pieza ya era una silueta cerrada.

### 11 · MADE IT WORK · *Propuesta*
- **Concepto y significado:** ingenio, el rebusque. Con lo que hay, funciona.
- **Inspiración:** las láminas técnicas despiezadas de los manuales de los 70 y el "arreglo" criollo.
- **Elementos:**
  - el satélite: la máquina seria;
  - la cinta en X, el alambre y la chancleta: la solución propia;
  - las ondas de señal: funciona.
- **Espalda:** lámina técnica despiezada, sin cotas, con el título como encabezado. Frase: DUCT TAPE ENGINEERING.
- **Pecho:** el satélite con la cinta y MADE IT WORK.
- **Tintas:** crema, mandarina y teal · tipografía B.
- **DTF:** las líneas guía discontinuas van a ≥ 1,4 mm, con trazos de ≥ 3 mm.

### 12 · WINDOWS DOWN · *Propuesta*
- **Concepto y significado:** disfrutar el ahora. El viaje es lo bueno.
- **Inspiración:** los paseos en carro con el perro asomado por la ventana.
- **Elementos:**
  - el perro con casco: la alegría simple;
  - el carro con aletas: el viaje;
  - los propulsores: el impulso;
  - los planetas que pasan: el paisaje.
- **Espalda:** diagonal de velocidad en vista lateral, con el título en stencil en la puerta. Frase: ENJOY THE RIDE.
- **Pecho:** la cabeza del perro en su casco por la ventana y WINDOWS DOWN.
- **Tintas:** crema, mandarina y amarillo · tipografía D.
- **DTF:** las líneas de velocidad terminan en puntas redondeadas de ≥ 1,4 mm. La burbuja del casco es solo contorno, sin transparencia.

---

## 3. Coherencia de las 12
| | Protagonista | Encuadre | Tipografía | Acentos |
|---|---|---|---|---|
| 01 | mano | vertical ascendente | A | M + V |
| 02 | luna | panorámica | C | A + V |
| 03 | cohete y pueblo | vertical alta | D | V + A |
| 04 | ciudad | plano general | B | V + T |
| 05 | alien | escena de calle | B | T + A |
| 06 | dos planetitas con casa | diagonal de planeta a planeta | C | V + T |
| 07 | guayo | diagonal dinámica | A | M + T |
| 08 | pescador | horizonte bajo | C | T + A |
| 09 | robot | circular | A | M + A |
| 10 | pocillo | bodegón | C | M + V |
| 11 | satélite | lámina técnica | B | M + T |
| 12 | perro | velocidad lateral | D | M + A |

Leyenda: M = mandarina, V = violeta, A = amarillo, T = teal.

## 4. Lanzamiento (sin cambios respecto a la Etapa 1)
- **Tanda 1:** 05, 10, 03, 07, 12 y 06.
- **Tanda 2:** 01, 02, 04, 08, 09 y 11.
