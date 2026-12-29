# Constructor de la portada por partes (diseño aprobable)

Estado: propuesta del agente arquitecto, revisada. Fecha: 2026-12-28.

## Decisiones
- **Datos:** tabla `store_pages` con la página entera como documento JSON, con `draft` y `published` y su número de versión. Las versiones anteriores van en `store_page_revisions` (se guardan las últimas 30).
  - Forma del documento: `{schema:1, sections:[{id,type,hidden,settings,blocks}]}`, con un máximo de 30 partes, 12 elementos por parte y 64 KB.
  - Dos niveles fijos: parte y elementos.
- **Tipos de parte definidos en la API.** Viven en `app/Services/Pages/sections/*.php` y los lee `SectionRegistry`. `SectionValidator` valida y el editor recibe el esquema por un endpoint. La web solo tiene el mapa tipo → componente, en `web/src/pagebuilder/registry.ts`, y salta los tipos que no conoce.
- **Portada por defecto de la plataforma:** `PageDefaults::home()`, con las 9 partes de hoy más las preguntas frecuentes (que leen de SEO). La siembra `ProductionSeeder` con `ensureDefaults()`, que nunca sobrescribe.
- **Convivencia:** la migración convierte `home_settings.blocks` y `sectionOrder`. Si `/api/pages/home` responde 404, la web arma la portada con lo viejo (`legacy.ts`).
- **Se queda donde está:** `enableCustomizer`, que sigue en `home_settings`. El permiso es `settings.home`.
- **Colores:** solo tonos de la marca (`paper`, `white`, `dark`, `accent-detail`), nunca un color libre. Tampoco HTML libre ni un separador libre.
- **Seguridad:** texto plano. Los enlaces aceptan `/`, `https`, `mailto`, `tel` y `wa.me`. Imágenes solo de la propia tienda. Bloqueo optimista con `baseVersion` (responde 409 si otro guardó antes). Auditoría al publicar.
- **API pública:** `GET /api/pages/{slug}`, en caché por versión publicada.
- **API del panel:** bajo `/api/admin/pages/{slug}`: `draft`, `publish`, `discard`, `reset-default`, `revisions` y `restore`.

## Tipos de parte
- **Se llenan solas:** hero, upcoming, tagMarquee, showcase, tagBento, studio, streetWall, categories, reviews y faq.
- **Tu contenido:** banner, productGrid (por temática, colección, categoría, lo nuevo, lo más vendido, oferta o elegidos a mano; en cuadrícula o deslizando), imageText, collectionFeature, announcement y benefits.

## Experiencia de uso
- Se diseña primero para el celular.
- Una vista previa real de la tienda (iframe con `?editor-preview=1` y `postMessage` del mismo origen).
- Al tocar una parte se abre una hoja de edición que sube desde abajo.
- Todo se guarda solo como «Cambios sin publicar». El botón fijo «Publicar cambios (n)» saca los cambios a la tienda.
- Siempre hay vuelta atrás: Deshacer y Rehacer, «Volver a como está publicada», «Versiones anteriores» y «Volver a la portada original».
- Toda parte nueva nace llena con contenido real de la tienda. Los límites se muestran como contador. Los avisos dicen el estado real («Ahora no se ve: no hay colección programada · Programar»).
- **Vocabulario en pantalla:**
  - «parte de la página», «elemento», «+ Agregar a la página»
  - «Oculto · el cliente no lo ve»
  - «Color de fondo» (Papel, Blanco, Oscuro de la marca)
  - «¿Qué productos mostrar?», «¿A dónde lleva?» (se elige de una lista, sin escribir la dirección)
  - Nunca se muestran id, JSON ni versiones numéricas.
- **Toques para lo común:** ocultar, 2; cambiar un texto, 2; cambiar una foto, 3; mover, 2 o arrastrar; agregar una parte, 3.

## Fases (revisadas)
- **F0.** Borrar el código viejo sin uso: HeroSection, HeroCard, HeroSlider, heroModel, ProductShowcase, PromoBanner, HomeCTA, HowItWorks, TrustStrip, CategoryTiles, featureIcons, HeroBackgroundFields, y los tipos y funciones de home que ya no se usan en `types/settings.ts` y `SettingsContext`.
- **F1 (2–3 días).** Lo mínimo que ya da valor:
  - Las tablas (borrador, publicado y versiones), la conversión de lo de hoy, el documento original y la validación de las 10 partes.
  - Pantalla «Tu portada»: lista con el ojo para ocultar, `⋯` con Subir, Bajar y Mover a…, y una hoja para editar los textos con «Listo».
  - Barra fija abajo con «Ver cómo queda» (la tienda a pantalla completa con lo no publicado, sin iframe) y «Publicar cambios (n)» con un resumen de lo que cambia.
  - En `⋯`: «Volver a como está en la tienda» y «Volver a la portada original».
  - Se guarda con cada acción, sin temporizador. Se mantiene el bloqueo optimista. Cada publicación guarda una versión, aunque su pantalla llega en F3.
- **F2.** «+ Agregar a la página» con catálogo y miniaturas; duplicar; las partes banner, productGrid e imageText; selector de foto (fotos de la tienda, subir, logos) y selector de destino del botón; quitar con Deshacer.
- **F3.** Vista previa en vivo en escritorio, tocar sobre la vista previa para editar, Deshacer y Rehacer de varios pasos, pantalla de Versiones anteriores, arrastrar con `@dnd-kit`, collectionFeature, announcement y benefits, recorte con punto de enfoque, recorrido de bienvenida y quitar el respaldo viejo.
- **F4.** Páginas libres `/p/{slug}`, con SEO y sitemap, y espacios antes y después del listado en colección y catálogo. Permiso `pages.manage`.
- **Después:** guardar sin conexión en el celular y compartir la vista previa por enlace.

## Pruebas
- **PHPUnit:** servicio, validador y API.
- **Vitest:** registro, renderizador, conversión vieja, estado del editor, enlaces y vista previa.
- **Navegador:** recorrido en 390 y 1280 px, contando toques.
- **Persona real:** el dueño hace los flujos desde su celular antes de cerrar F2.
