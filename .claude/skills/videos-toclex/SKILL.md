---
name: videos-toclex
description: Estudio de producción de videos de TOCLEX (la tienda de ropa del Marketplace) con Remotion - reels 9:16 elaborados para Instagram, TikTok y Facebook con los productos reales, las prendas personalizables y sus modelos 3D girando, la página web, ofertas y cierre con la marca, que se suben directo a Social Media → Galería. Usar cuando el usuario pida un video, reel, short o TikTok de TOCLEX, "hazme un video de …", "un video de los hoodies / gorras / la oferta / la página", ideas de videos para la tienda, revisar qué videos ya se subieron, o ajustar un video ya hecho. No es para los videos de reflexión (esa es la skill videos-reflexion) ni para las piezas del Estudio del panel.
---

# Videos de TOCLEX (estudio de producción)

Proyecto: `D:\Remotion\toclex` (Remotion 4, usa las librerías de `D:\Remotion\bar2d`). Todo se corre
desde esa carpeta. Responder siempre en español.

- Guía de guiones y escenas: [guiones.md](guiones.md). Léela antes de escribir un guion.
- Producción, 3D, render, revisión y subida: [produccion.md](produccion.md).

## Flujo

1. **Qué hay ya publicado**: `node tools/toclex.mjs galeria` (historial del servidor) y
   `guiones/registro.jsonl` (lo que subió esta skill). No repetir el mismo producto con el mismo
   enfoque de un video reciente; si se repite, cambiar ángulo, escenas y fondos.
2. **Datos reales**: `node tools/toclex.mjs datos`. Baja de la API pública de la tienda la marca
   (colores, logos, web, redes), los productos con fotos y precios, y las prendas personalizables con
   su modelo 3D (`public/datos/*.json`). Elegir productos y modelos SOLO de ahí, por su id.
3. **Idea y guion**: proponer al usuario 1-3 ideas en una línea cada una si no dio el enfoque; si lo
   dio, escribir directo `guiones/<nombre>.json` siguiendo `guiones.md`.
4. **3D** (si el guion lleva `giro3d`): descomprimir el `.glb` y renderizar el giro con Blender
   (`produccion.md`).
5. **Render**: `npx remotion render src/index.ts Toclex out/<nombre>.mp4 --props=guiones/<nombre>.json`.
6. **Revisar** los cuadros antes de subir (`produccion.md` → Revisión). Corregir y volver a
   renderizar hasta que pase la lista de control.
7. **Subir** a la Galería con su texto del post y hashtags:
   `node tools/toclex.mjs subir out/<nombre>.mp4 --titulo "…" --texto "…" --hashtags a,b --productos 21,17 --guion <nombre>`.
8. Avisar al usuario: título, duración, qué productos, y que está en **Social Media → Galería**.

## Acceso (seguridad)

- La subida usa un **token de Galería** (`tgx_…`) que el usuario crea en **Administración → Configuración → Conexiones →
  Subir videos a la Galería**. Solo sirve para subir y para listar la Galería: no abre el panel.
- Vive en `%USERPROFILE%\.toclex.env` como `TOCLEX_TOKEN=…`. Si falta o venció, pedirle al usuario que
  lo cree y lo guarde ahí él mismo. **Nunca** pedir que lo pegue en el chat, nunca imprimirlo, nunca
  escribirlo en archivos del proyecto ni en la skill.
- Los datos (`datos`) son públicos y no usan el token. El token solo viaja por HTTPS
  (`https://api.toclex.com/api`); `TOCLEX_API` / `TOCLEX_WEB` apuntan a local solo para pruebas.
- Nunca usar correo y contraseña del usuario ni tokens de sesión del panel.
