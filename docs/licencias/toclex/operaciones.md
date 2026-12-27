# Operaciones de TOCLEX: quién hace qué y cuándo

Los agentes de Claude Code no trabajan solos: arrancan cuando el dueño lo dice. Esta es la rutina que la sesión principal sigue para encargarle a cada uno lo suyo. El equipo está en [equipo-agentes.md](equipo-agentes.md).

## «Arranquemos la semana» (el dueño lo dice, normalmente el lunes)

La sesión principal hace, en este orden:

1. **Mira el calendario.** Revisa qué hay en los próximos 30 días: lanzamientos (`launchDate` de cada `*-campana.json`), publicaciones programadas en la app, festivos (`curl -s https://date.nager.at/api/v3/PublicHolidays/<año>/CO`), quincenas y fiestas de la región.
2. **Encarga lo fijo de cada semana:**
   - **community-toclex**: el plan de contenido de marca de la semana, con las piezas listas en `recursos/marca/contenido/`. Antes debe revisar cómo le fue a lo de la semana pasada. No puede pisar los días de lanzamiento.
   - **atencion-toclex**: revisar las conversaciones y comentarios de la semana (lo que respondió la IA y lo que quedó en «Necesita asesor») y proponer correcciones a la base de conocimiento y a las reglas de los agentes.
3. **Encarga lo que toca según la fecha** (tabla de abajo).
4. **Entrega al dueño un resumen corto:**
   - qué hizo cada agente;
   - las piezas para revisar;
   - lo que hay que publicar o programar esa semana;
   - las correcciones que se aplicaron en la app (con commit y, si hace falta, el comando de Artisan);
   - las preguntas de negocio.

## Lo que toca según la fecha

| Cuándo | Quién | Qué |
|---|---|---|
| 30 días antes de un lanzamiento | campana-toclex | Revisar el plan, la fecha (festivos, quincenas, eventos) y lo que falta producir |
| 14 días antes | atencion-toclex | Preparar la base de conocimiento con lo que el público va a preguntar (fecha, precio, tallas, cómo comprar) |
| 7 días antes | auditor-tienda-toclex | Revisar la tienda lista para el lanzamiento: productos, enlaces y camino de compra |
| 3 a 5 días antes de la expectativa | el dueño, en la app | «Programar en redes» en la colección |
| 7 días después | campana-toclex | Revisar resultados contra las metas del plan y ajustar el sostenimiento |
| 7 días después | atencion-toclex | Revisar las preguntas del lanzamiento y la postventa de los primeros pedidos |
| Cada mes (primera semana) | auditor-tienda-toclex | Revisión general de la tienda |
| Cada mes (primera semana) | community-toclex | Informe del mes: qué funcionó y qué cambia |
| Cada 3 meses o después de un cambio grande | auditor-seguridad | Auditoría de seguridad |
| Cuando haya colección nueva | director-coleccion-toclex → fotografo-toclex → campana-toclex → estudio-video-toclex | Diseños, fotos, plan de campaña y reels |

## Reglas

- Ningún agente gasta créditos de ElevenLabs sin una autorización con monto del dueño.
- Lo que tenga que llegar a la app (base de conocimiento, correcciones, planes) lo aplica la sesión principal con commit y, si hace falta, un seeder que el dueño corre con Artisan.
- Al dueño solo se le pregunta lo de negocio.
- Todo queda en el repo local: piezas en `recursos/`, informes en `docs/licencias/toclex/`.
