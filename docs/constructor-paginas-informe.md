# Constructor de páginas: informe (28 dic 2026)

Todo está sin commit, en `api/` y `web/`. El diseño está en `constructor-paginas.md`.

## Estado de las pruebas

| Prueba | Resultado |
|---|---|
| PHPUnit, suite completa | 923 pruebas en verde (2 omitidas y 1 incompleta, que ya estaban) |
| Vitest, suite completa | 525 pruebas en 66 archivos, en verde |
| tsc (`tsconfig.app.json`) | Sin errores |

## Qué se hizo

- **Fase 0, limpieza.**
  - Se quitaron 18 archivos de la portada vieja que nada usaba: el hero de tarjetas, ProductShowcase, PromoBanner, HowItWorks, TrustStrip, FeaturedProducts y otros.
  - Se quitaron también sus tipos en `types/settings.ts` y 6 funciones sin uso de `SettingsContext`.
- **Fase 1, «Tu portada» (Configuración → Portada).**
  - Partes que se pueden ocultar, mover y cuyos textos se pueden editar.
  - Cambios sin publicar, «Publicar cambios» con un resumen de lo que cambia, y vista previa con `noindex` y sin analítica.
  - Bloqueo si dos personas editan a la vez: un 409 con «Cargar sus cambios».
  - Tablas `store_pages` y `store_page_revisions` (se guardan las últimas 30). La portada de hoy se convierte sola al migrar.
- **Fase 2.**
  - Botón «Agregar a tu portada» con catálogo de partes: Banner, Productos elegidos y Foto con texto.
  - Selectores de foto (de la tienda, subir o logos de la marca) y de destino («¿A dónde lleva?»).
  - Duplicar, y quitar con «Deshacer».
  - `LinkSanitizer` en la API y en la web.
- **Fase 3.**
  - Vista previa en vivo: en computador, al lado del editor; en celular, en una pestaña.
  - Tocar una parte en la vista previa para editarla.
  - Arrastrar para ordenar (@dnd-kit) y deshacer o rehacer hasta 50 pasos.
  - «Versiones anteriores» con «Usar esta versión».
  - Partes nuevas «Colección elegida» y «Beneficios».
  - Punto importante de la foto y recorrido de bienvenida.
- **Fase 4.**
  - El editor quedó reutilizable (`PageEditor.tsx`).
  - Páginas de campaña en `/p/{dirección}` (Marketing → Páginas). Cada una tiene:
    - SEO propio y entra en el sitemap;
    - redirección 301 si se le cambia la dirección;
    - un 404 amable si no existe.
  - Espacios arriba y abajo de los productos en `/catalogo` y `/coleccion/:slug`.
  - Permiso nuevo `pages.manage`.

## Lo que se cuestionó y por qué

- **Ocultar las preguntas frecuentes también quita el FAQPage del SEO.** Google penaliza un schema con preguntas que no se ven. El H1 queda solo para buscadores y lectores de pantalla.
- **Las partes propias de la portada se ocultan, no se quitan.** Así no se pierde su configuración.
- **«Más vendidos» quedó como «Los mejor calificados».** Hoy no hay un conteo real de ventas por producto.
- **No se hizo una parte «Catálogo».** «Productos elegidos» con «Ver todo» ya cubre ese caso.
- **No se hizo la «Franja de anuncio».** El módulo Anuncios ya hace eso; en «Agregar» hay una tarjeta que lleva a Anuncios.
- **Se mantiene el respaldo de la portada vieja (`legacy.ts`).** Si la web sube antes de correr la migración, la portada no se queda vacía.
- **La portada sigue con el permiso `settings.home`.** Así nadie pierde acceso. Quien ya editaba la portada recibe también `pages.manage`.
- **Los datos de Google de una página se guardan sin «Publicar».** Son datos de la página, no del diseño.

## Arreglo aparte: ventas de caja ≠ pedidos

Las ventas del POS se guardan en la tabla `orders` con `saleChannel = POS`, y el Resumen, la lista de pedidos y sus cifras las contaban como pedidos. Por eso las ventas pagadas salían «por despachar».

- **API (`OrderService`):**
  - La lista de pedidos y `/orders/stats` muestran solo los de la tienda. `saleChannel=POS` sirve solo para contar las ventas de caja.
  - Una venta de caja no puede pasar a «preparando», «enviado» ni «entregado».
  - Prueba: `tests/Feature/Flows/Orders/PosSalesAreNotOrdersTest.php`.
- **Resumen:**
  - «Pedidos web», «Por despachar» y «Últimos pedidos» cuentan solo los pedidos de la tienda.
  - Hay una tarjeta nueva «Ventas en caja», con los fiados pendientes.
  - En Pendientes aparece «Fiados por cobrar».
  - «Ingresos de la tienda» muestra los pagos en línea.
- **Despachos** ya dejaba fuera las ventas de caja.

## Para producción, al hacer el commit

1. API: `php artisan migrate --force`, que corre `2026_12_29_000002_create_store_pages` y `2026_12_29_000003_add_landing_pages_to_store_pages`. No hace falta seeder.
2. Web: `npm install` (para @dnd-kit) y `npm run build`, sin source maps; luego borrar `dist/_poster.html`.
3. No subir `web/project-app-biomantenimiento/`, `public/_poster.html` ni las fotos de prueba de `api/public/uploads/pages` (git ya las ignora).

## Pendientes

- Espacios en las páginas de categoría.
- `og:image:width/height` en las páginas de campaña.
- «Más vendidos» con ventas reales.
- Borrar fotos subidas que ya no se usen.
- Quitar el respaldo de la portada vieja cuando producción responda 200 en `/api/pages/home`.
- Probarlo el dueño desde su celular.

## Capturas

Están en `C:\Users\Kondory\AppData\Local\Temp\claude\s\391010480400\scratchpad\qa\`, en las carpetas `portada`, `portada-f2`, `portada-f3` y `portada-f4`.
