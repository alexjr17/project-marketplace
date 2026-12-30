---
name: coleccion-toclex
description: Conduce una colección de ropa de TOCLEX (la licencia de Vexa Marketplace) de principio a fin, paso por paso y en orden, con los agentes del equipo (director, fotógrafo, campaña, estudio de video y el revisor). Usar cuando el dueño diga "hagamos una colección", "nueva colección", "colección 04", "sigamos con la colección", "en qué paso vamos", "qué falta de la colección", o pida cualquier parte de una colección (diseños, fotos con modelo, mockups, portada, productos, campaña, reels).
---

# Colección TOCLEX, paso por paso

Responde siempre en español. Esta skill existe porque la Colección 03 MARKED (7 diseños) costó 26.328 créditos, el 33 % se botó y hubo 45 correcciones del dueño, casi todas por orden roto y reglas que existían pero no estaban cargadas. Lee `docs/licencias/toclex/retrospectiva-coleccion-03.md` una vez si no la conoces.

## Las cuatro reglas de esta skill

1. **Tú coordinas, los agentes hacen.** La sesión principal no genera arte, fotos ni videos por su cuenta: encarga al agente del paso (`director-coleccion-toclex`, `fotografo-toclex`, `campana-toclex`, `estudio-video-toclex`) con el paso, los insumos y la autorización con monto. En MARKED la sesión principal hizo 80 de 84 generaciones sin las reglas de los agentes.
2. **Un paso a la vez, en orden.** No se abre un paso sin cerrar el anterior en `ESTADO.md` (entregables + aprobación del dueño + créditos gastados).
3. **El revisor cuestiona antes de gastar y antes de mostrar.** Antes de cada gasto y al cerrar cada paso, lanza `revisor-coleccion-toclex` con el plan o la entrega. Si dice CORREGIR o PARAR, corrige antes de ir al dueño. Al dueño le llega algo ya revisado.
4. **Cada lección va al archivo del agente y al paso a paso**, no solo a la memoria. Al terminar, sincroniza las dos copias de los agentes (ver «Copias de los agentes»).

## Al empezar o retomar

1. Lee `docs/licencias/toclex/paso-a-paso-coleccion.md` y el `recursos/colecciones/<coleccion>/ESTADO.md` (si no existe, créalo con la plantilla de abajo).
2. Lee el archivo del agente del paso actual antes de lanzarlo y corrígelo si no sabe lo último.
3. Dile al dueño en tres líneas: en qué paso vamos, qué se necesita de él para seguir y cuánto llevamos gastado del presupuesto.
4. Trabaja la colección en una sesión dedicada: si el dueño mezcla otros temas, termina o pausa el paso y anótalo en `ESTADO.md` antes de cambiar.

## Los pasos

Cada paso dice qué se le pide al dueño **para empezar**, qué deciden los agentes, qué cuesta y con qué se cierra. Lo que no está en «Se pide al dueño» no se le pregunta.

### Paso 0 · Arranque (una sola pregunta con todo)
- **Se pide al dueño, todo junto:**
  - prenda (básica u oversize) y la referencia real del proveedor: fotos de frente, espalda y caída en hombre y mujer;
  - número de diseños, cerrado;
  - inspiración, si la hay;
  - precio de venta;
  - colores de venta (por defecto Negro, Azul Marino, Vinotinto y Blanco);
  - fecha tentativa o restricción de calendario;
  - inventario o bajo pedido;
  - pareja: la guardada de otra colección o una nueva;
  - cuenta de ElevenLabs, saldo y presupuesto total de créditos.
- **Hace:** el `campana-toclex` propone fecha si no la hay. Tú armas el presupuesto por paso (abajo) con margen de una repetición y el revisor lo revisa.
- **Cierra con:** `ESTADO.md` creado con esos datos y el presupuesto aprobado por el dueño.

### Paso 1 · Concepto (director)
- **Se pide al dueño:** nada más que el paso 0.
- **Decide el director:** brief de prenda, universo, fórmula de la colección y una ficha por diseño (significado y metáfora, sin clichés ni ropa literal). De una referencia externa toma actitud, color y estética; nunca nombre, letras ni portada.
- **Costo:** 0 créditos en fichas; tableros solo con prueba barata (gpt-image-2 1K low, sin referencias).
- **Cierra con:** el dueño aprueba concepto y fichas.

### Paso 2 · Dirección de arte y piloto (director)
- **Decide el director:** paleta oscura y clara, tipografía integrada en la imagen, retícula, semitono por elemento y un diseño piloto.
- **Costo:** prueba barata + final 2K del piloto (dos cifras en una pregunta).
- **Cierra con:** el dueño aprueba el piloto en los 4 colores de venta.

### Paso 3 · Arte final, DTF y tonalidades (director)
- **Decide el director:** las finales una por una con el piloto de referencia, en 2K; la versión clara diseñada; PNG para DTF; hoja de control de todos contra el original, con zoom en bordes sobre claro y color, marcas y erratas.
- **Costo:** por diseño, prueba barata + final 2K. Si un diseño se rechaza 2 veces, se cambia entero dentro de la fórmula.
- **Cierra con:** cada diseño aprobado en los 4 colores. Se sube a **Administración → Colecciones** (desde ahí la base de datos es la fuente de verdad).

### Paso 4 · Productos y colores (sesión principal)
- **Se pide al dueño:** nada si el paso 0 está completo (precio, colores, inventario).
- **Hace la sesión principal:** «Proponer colores de prenda»: 7 por diseño, 4 a la venta y 3 de muestra. Crea los productos con el precio real y escribe las descripciones con las reglas de `campana-toclex`.
- **Cierra con:** productos creados y el revisor confirma 7 colores por diseño.

### Paso 5 · Pareja y set (fotógrafo)
- **Se pide al dueño:** elegir el set entre las opciones vistas con la pareja encima, y aprobar el casting si la pareja es nueva.
- **Decide el fotógrafo:** lista de todas las imágenes de la sesión y sus usos (ficha, redes, portada 16:9 y 4:5, mockups), sets en prueba barata vacíos, previsualización local con la pareja, luz neutra sobre el estampado.
- **Cierra con:** set elegido y presupuesto de la sesión aprobado.

### Paso 6 · Poses y estampado (fotógrafo)
- **Se pide al dueño:** aprobar la lista completa de poses (frentes y espaldas) antes de la primera, y cada pose.
- **Decide el fotógrafo:** plano de planta por pose; una pose a la vez; estampado en local con el arte de la base de datos; nunca mover un ajuste manual del dueño.
- **Costo:** por pose, 1K + upscale solo la elegida, o 2K directo si así se cotizó.
- **Cierra con:** fotos aprobadas y seeders de fotos.

### Paso 7 · Mockups por color (fotógrafo)
- **Decide el fotógrafo:** set de la colección armado como estudio, referencia del proveedor, escala calibrada con las fotos con modelo, bordes revisados sobre claro.
- **Cierra con:** mockups aprobados y fotos de cada color de venta pintadas con el pintor real.

### Paso 8 · Portada (fotógrafo o sesión principal con sus reglas)
- **Decide el agente:** uno de espaldas con el diseño principal y el otro de frente con su escudo, sin texto, personas a la derecha. Dos pruebas baratas con una sola lámina de referencias, y luego una final.
- **Se pide al dueño:** elegir la prueba. Su composición no se cambia en la final.
- **Cierra con:** 16:9 y 4:5 aprobadas.

### Paso 9 · Campaña (campaña)
- **Se pide al dueño:** aprobar la idea central, la frase y el calendario; confirmar ciudad de Marketplace y acceso anticipado.
- **Decide el agente:** las 16 piezas, los textos y qué piezas necesitan IA y su costo.
- **Cierra con:** plan aprobado y piezas en local.

### Paso 10 · Reels y clips (estudio de video)
- **Se pide al dueño:** aprobar la lista de clips con su costo, reusando lo ya pagado.
- **Antes de delegar:** los subagentes pueden quedar bloqueados por el permiso del modo automático al usar ElevenLabs. Si el agente debe gastar, que deje listo el prompt y la foto, y la generación la lanza la sesión principal con la autorización del dueño.
- **Cierra con:** reels revisados cuadro por cuadro y entregados; avisos de avance al 50 % y al terminar.

### Paso 11 · Producción (sesión principal)
- Commit y push a `main` de `api/` y `web/` solo cuando el dueño lo pida. Decirle qué Artisan correr (lista en el paso a paso).

## Presupuesto de referencia (créditos cobrados, cuenta con descuento del 50 %)

| Paso | Lo esperado | MARKED real |
|---|---|---|
| Concepto + piloto | 300–800 | 1.297 |
| Arte final (por diseño) | 400–700 | 10.435 / 7 |
| Pareja y fotos | 3.000–4.000 | 9.345 |
| Mockups | 900–1.400 | 1.357 |
| Portada | 400–600 | 840 |
| Clips (2 de 3 s) | ≈ 3.054 | 3.054 |

Sin descuento, todo vale el doble. Si un paso pasa el 120 % de lo presupuestado, se para y se avisa al dueño.

## Plantilla de `ESTADO.md`

```
# <NOMBRE> · Collection NN — estado
Prenda: · Diseños: · Precio: · Colores de venta: · Inventario/bajo pedido: · Fecha tentativa:
Pareja: · Referencia del proveedor: <ruta> · Cuenta ElevenLabs: · Presupuesto: X (gastado: Y)

| Paso | Estado | Aprobó el dueño | Créditos | Notas |
|---|---|---|---|---|
| 0 Arranque | | | | |
...
Pendientes del dueño:
```

## Copias de los agentes

Los agentes viven en `d:\laragon\www\project-marketplace\.claude\agents\` (la copia versionada) y en `C:\Users\Kondory\.claude\agents\` (la que carga Claude Code desde `web/`). Después de editar uno, cópialo a la otra carpeta y comprueba con `diff -q` que son iguales.
