# Equipo de agentes de TOCLEX

Quién hace qué para que la marca funcione por todos los lados. Los agentes de Claude Code viven en `.claude/agents/` (copia en `~/.claude/agents/`); los de la app atienden solos en producción.

## Agentes que atienden solos en la app

| Agente | Dónde | Qué hace |
|---|---|---|
| Asistente del chat | Chat de la web, WhatsApp, mensajes directos de Instagram y Facebook | Responde dudas, busca productos, explica la personalización, tallas, envíos y pagos; pasa a una persona cuando hace falta |
| Agente de Comunidad | Comentarios de Instagram y Facebook | Responde como vendedor; si no sabe, pide un momento y avisa al equipo por correo y en la campana |

## Agentes de Claude Code (los llama la sesión principal)

| Agente | Área | Qué entrega |
|---|---|---|
| `director-coleccion-toclex` | Colecciones | Universo creativo, diseños, arte para DTF y tonalidades |
| `fotografo-toclex` | Fotografía | Fotos con modelo en pareja, láminas y mockups por color |
| `estudio-video-toclex` | Video | Reels de campaña en Remotion (con IA de video solo con monto autorizado) |
| `campana-toclex` | Lanzamientos | Plan de campaña de cada colección, fechas según festivos y quincenas, calendario que la app programa sola |
| `revisor-coleccion-toclex` | Control de colecciones | Cuestiona cada plan antes de gastar créditos y cada entrega antes de mostrarla al dueño, contra el paso a paso y los errores de MARKED; veredicto seguir / corregir / parar |
| `community-toclex` | Marca y comunidad | Plan semanal de contenido de marca sin depender de productos, piezas listas, rutina de interacción, aliados locales e informe de resultados |
| `auditor-tienda-toclex` | Tienda online | Recorre toclex.com como comprador (celular y computador): camino de compra, productos, velocidad, Google, confianza y tienda lista antes de cada lanzamiento |
| `disenador-tienda-toclex` | Diseño de la tienda | Rediseña de verdad la portada y las páginas de la tienda (estructura, layout, cómo se muestran productos y colecciones) y lo construye en el código, con capturas revisadas; cuestiona la estructura antes que los textos |
| `auditor-seguridad` | Seguridad | Permisos, datos de clientes, inyecciones, pagos; cada 3 meses o tras un cambio grande |
| `atencion-toclex` | Atención y postventa | Revisa conversaciones y comentarios reales, mantiene la base de conocimiento, propone mejoras a los agentes de la app y escribe los mensajes de postventa |

## Cómo se conectan

- **Colección nueva:** el dueño dice «hagamos una colección» y la sesión principal usa la skill `coleccion-toclex`: paso 0 con todos los datos de negocio → director → productos → fotógrafo → campaña (+ estudio de video) → «Programar en redes». El revisor entra antes de cada gasto y al cerrar cada paso, y el estado queda en `recursos/colecciones/<coleccion>/ESTADO.md`.
- **Semana a semana:** community arma el contenido de marca; no pisa los días de lanzamiento de campaña.
- **Atención:** los agentes de la app responden; atención revisa lo que respondieron y corrige la base de conocimiento y sus reglas; las preguntas repetidas en redes pasan de community a atención y vuelven como contenido útil.

## Cuándo trabaja cada uno

No arrancan solos: el dueño dice «arranquemos la semana» y la sesión principal sigue [operaciones.md](operaciones.md).

## Reglas de todos

- Nada de créditos de ElevenLabs sin una autorización con monto.
- Solo datos reales: nada de precios, envíos o testimonios inventados.
- Lo creativo y técnico lo deciden los agentes; al dueño solo se le pregunta lo de negocio.
- Producción sin accesos: lo que llega a la app va en archivos del repo y un seeder que el dueño corre con Artisan.
