# Tipos de recurso de campaña (para la sección Campaña del panel)

> Propuesta del director de campaña, 2026-12-25. Sirve para cualquier colección, no solo CONSTRUCTED SPIRITS.
> Objetivo: que la sección **Campaña** de la colección (acordeón cerrado al abrir la vista) muestre todos los recursos de la campaña en tarjetas, y que al hacer clic en uno se abra un **modal con su detalle**.

---

## 1. Campos comunes a todos los recursos

Todo recurso de campaña tiene esto, sea del tipo que sea:

| Campo | Tipo | Notas |
|---|---|---|
| `type` | lista fija (ver §2) | Define qué campos extra tiene y cómo se pinta |
| `title` | texto corto | Ej.: «Reel lanzamiento», «Carrusel 08 MENDED» |
| `status` | lista: `idea` · `en_produccion` · `por_aprobar` · `aprobado` · `publicado` · `archivado` | Chip de color en la tarjeta. Solo el dueño pasa a `aprobado` |
| `phase` | lista: `base` · `expectativa` · `lanzamiento` · `sostenimiento` · `cierre` | Para agrupar y ordenar |
| `channels` | varios: `web` · `instagram` · `tiktok` · `facebook` · `whatsapp` · `pauta` | Íconos en la tarjeta |
| `format` | lista: `16:9` · `4:5` · `1:1` · `9:16` · `texto` · `audio` | Con medida en px de referencia (ver §3) |
| `pieceIds` | varios diseños de la colección (opcional) | Enlace a los diseños que muestra (ej.: 08) |
| `media` | lista ordenada de archivos (imagen o video) | Lo que se ve; la primera es la miniatura |
| `scheduledAt` | fecha y hora (opcional) | Real; además `relativeDay` (ej.: -7, 0, +3) para planear antes de tener fecha |
| `owner` | texto o lista: `director-campana` · `fotografo` · `videos` · `dueno` · `sesion-principal` | Quién lo hace |
| `creditsEstimate` / `creditsSpent` | número (opcional) | Créditos de ElevenLabs; se muestra si es mayor que 0 |
| `notes` | texto largo (opcional) | Comentarios de revisión |
| `sortOrder` | número | Orden dentro de su grupo |

**Tarjeta en la lista** (igual para todos): miniatura (primer `media` o un ícono del tipo si no hay imagen), título, chip de estado, formato, canales, fecha (real o «D-7»). Si gasta créditos, una etiqueta pequeña con el número.

**Modal de detalle** (base común): cabecera con título, tipo y estado; a la izquierda el visor de `media` (con el visor de pantalla completa que ya existe en el kit: ImageViewer); a la derecha los datos y, abajo, los botones Editar, Descargar (cada archivo y todo en .zip con carpeta por pieza) y Cambiar estado. Cada tipo agrega su bloque propio (§2).

---

## 2. Tipos

Grupos sugeridos para el acordeón: **Base** (1–4) · **Imágenes** (5–7) · **Redes** (8–10) · **Textos** (11) · **Plan** (12–13) · **Resultados** (14).

### Base

**1. Set de estudio** (`scene`), uno por colección. Ya existe en la colección (`sceneImage`, `scenePrompt`, `concept.photoScene`); aquí solo se muestra.
- Datos: imagen del set, prompt, descripción de luz y elementos.
- Detalle: imagen grande, prompt con botón Copiar, descripción, y «Se usa en»: lista de recursos que lo usan.

**2. Modelos** (`models`), los de `photoModelIds`; ya existen.
- Datos: foto, nombre, si está fijo (candado), papel (masculino o femenino).
- Detalle: foto, nombre, candado, y la galería de las fotos de la colección donde sale.

**3. Brief de campaña** (`brief`), uno por colección.
- Datos (texto): objetivo, público, verdad de la colección, idea central, frase de campaña, cierre fijo, tono (qué sí y qué no).
- Detalle: ficha de lectura con esos apartados. Es lo primero que lee cualquier agente o persona antes de hacer una pieza.

**4. Sistema visual** (`visual_system`), uno por colección.
- Datos: paleta (hex + uso; puede leer `concept.palette`), letras (titular, acento, microtexto), posición y versión del logo, márgenes, zonas seguras, encuadres repetibles (A, B, C, D con imagen de ejemplo), lista de prohibidos.
- Detalle: muestras de color, ejemplos de letra, una imagen de ejemplo por encuadre y la guía en texto.

### Imágenes

**5. Portada / hero** (`hero`)
- Datos: imagen 16:9 + recorte móvil 4:5 (dos `media` con etiqueta), titular, subtítulo, texto del botón, destino (página de la colección, banner de inicio, portada de perfil).
- Detalle: vista previa en los dos recortes, uno al lado del otro; textos; destino.

**6. Lookbook** (`lookbook`)
- Datos: lista ordenada de fotos (cada una con su diseño y lado: frente o espalda), caption general, cuántas van en Instagram y cuántas en la página.
- Detalle: tira ordenada con número de posición (arrastrar para reordenar al editar), marca de qué fotos van a Instagram, caption.

**7. Fotos de los diseños** (`piece_photos`), solo lectura: las fotos con modelo (`modelFrontImage`, `modelBackImage`) y las láminas (`mockupImage`) que ya están en cada diseño.
- Datos: se leen de los diseños; no se duplican.
- Detalle: cuadrícula por diseño (frente, espalda y lámina) con enlace al diseño. Así la campaña ve todo su material sin volver a subirlo.

### Redes

**8. Publicación de feed / carrusel** (`post`)
- Datos: slides ordenadas (4:5 o 1:1), caption, hashtags, CTA, canal, fecha, enlace de la publicación cuando ya está publicada.
- Detalle: visor de slides en un marco con proporción de celular, caption con botón Copiar (todo junto: caption + hashtags), número de caracteres, enlace publicado.

**9. Historia** (`story`)
- Datos: frames 9:16 ordenados; por frame: sticker o interacción (encuesta, cuenta regresiva, enlace, pregunta) con su texto; destacada a la que va.
- Detalle: frames en marco 9:16 con la **zona segura marcada** (sombreado arriba, abajo y a la derecha), lista de stickers por frame, destacada.

**10. Reel / video** (`reel`)
- Datos: video (mp4), portada 4:5, duración, guion por tomas (tiempo, imagen, texto en pantalla, sonido), música, voz (sí/no y quién), subtítulos, enlace a la Galería o a la publicación.
- Detalle: reproductor 9:16 con zona segura marcada (se puede apagar), portada, tabla del guion, música y voz, créditos si usó voz.

### Textos

**11. Texto** (`copy`), con `subtype`: `titular` · `descripcion_corta` · `descripcion_larga` · `manifiesto` · `caption` · `hashtags` · `cta` · `ficha_producto`.
- Datos: texto, subtipo, canal, diseño (si es caption por diseño), límite de caracteres sugerido.
- Detalle: texto grande con botón Copiar, contador de caracteres contra el límite, a qué piezas está ligado.

### Plan

**12. Calendario** (`calendar`). No es un archivo: es una **vista** de todos los recursos que tienen `scheduledAt` o `relativeDay`.
- Datos: los de cada recurso + fecha D0 de la colección (cuando el dueño la fija, los `relativeDay` se vuelven fechas reales).
- Detalle: lista por día (D-7 … D+21) o semana, con la tarjeta de cada pieza, su canal y estado. Clic en la pieza → su modal.

**13. Oferta** (`offer`), la define el dueño.
- Datos: nombre, condición (ej.: preventa, 2 por X), precio o descuento, vigencia (desde/hasta), canales, código si lo hay.
- Detalle: ficha con la vigencia (y aviso cuando está por vencer), piezas que la mencionan.

### Resultados

**14. Resultados** (`results`), uno por pieza publicada (o por fase).
- Datos: fecha de corte, alcance, reproducciones, guardados, compartidos, clics, mensajes a WhatsApp, ventas atribuidas; aprendizaje (texto: qué cambiar).
- Detalle: números del corte, comparación con las otras piezas del mismo tipo y la nota de aprendizaje. Resumen arriba en el acordeón: diseño con más guardados y canal con más mensajes.

---

## 3. Medidas de referencia por formato

| Formato | Medida | Uso |
|---|---|---|
| 16:9 | 2560×1440 (mín. 1920×1080) | Portada web, banner |
| 4:5 | 1080×1350 | Feed, carruseles, lookbook, portada de reel, recorte móvil de la portada |
| 1:1 | 1080×1080 | Catálogo de WhatsApp, miniatura de producto |
| 9:16 | 1080×1920 (zona segura: libres 250 px arriba, 340 px abajo y 120 px a la derecha) | Historias, reels, estados de WhatsApp |

---

## 4. Qué se ve al abrir la sección (propuesta de orden)

1. **Acordeón «Campaña» cerrado**. En la cabecera: idea central, fase actual, conteo por estado (ej.: «12 aprobados · 4 por aprobar») y D0 si ya hay fecha.
2. Al abrirlo, la franja **Base** (set, modelos, brief, sistema visual) en tarjetas pequeñas.
3. Luego **Imágenes**, **Redes**, **Textos**, **Plan** y **Resultados**, cada grupo con sus tarjetas y un filtro por fase y estado.
4. Clic en cualquier tarjeta → **modal de detalle** del tipo.
5. Tipos 1, 2 y 7 se leen de la colección y sus diseños (no se duplican). Los demás son recursos nuevos de la campaña, una tabla propia ligada a la colección.
