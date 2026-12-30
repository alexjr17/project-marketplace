# App «Tendora»: licencias y distribución (diseño)

> Nombre provisional del servicio: **Tendora** (se cambia con `PLATFORM_NAME` en el .env del API, `api/config/platform.php`). La app del SuperAdmin y el agente vendedor lo leen de ahí.


> Estado: **propuesta para aprobar**. No se ha creado código, tablas ni cuentas.
> Fecha: 2026-12-28. Regla del dueño: **no hay presupuesto, todo debe costar $0 al mes**. Lo de pago queda aparte, en «Cuando haya ingresos».
> Las cifras verificadas llevan su fuente al final de cada sección. Lo que no se pudo confirmar dice **(verificar)**.

---

## Parte 1. Para el dueño

### 1. Recomendación central

Propongo una app nueva, **Tendora**, que solo ve el SuperAdmin en la licencia principal. Tiene dos módulos:

1. **Licencias**: el módulo que hoy está en Administración → Configuración → Licencias, movido tal cual.
2. **Distribución**: un CRM de ventas con un **agente comercial de IA**. El agente:
   - **busca e investiga** negocios que encajan (fuentes gratis, sección 3) y los califica;
   - **redacta** el primer mensaje, personalizado para cada negocio;
   - **espera su aprobación**: nada sale a un desconocido sin su visto bueno, y usted lo envía con un clic;
   - **conversa** con quien responde o llega solo, contesta las dudas con la información del servicio, manda el video que le sirve a ese cliente y **agenda la demo** en su Google Calendar con Google Meet.

Cuando el cliente compra, el botón **«Crear licencia»** abre el asistente actual con los datos ya llenos.

**Todo esto funciona gratis** con el Hostinger que ya tiene, su cuenta de Google, una cuenta gratuita de IA (Groq), el correo que trae el hosting y su suscripción de Claude Code, que ya paga. Usted no paga nada nuevo.

**Hasta dónde llega gratis (al mes, con 22 días hábiles):**

| Qué | Capacidad gratis | Qué la limita |
|---|---|---|
| Prospectos investigados | **400 a 600** (unos 20 a 30 por día) | Cuota diaria de la IA gratis y las sesiones de Claude Code |
| Primeros correos enviados | **200 a 400** (máximo 20 por día) | Cuidar la reputación del correo. El hosting permite 100 por día. |
| Mensajes por WhatsApp o Instagram | Los que usted mande a mano (recomiendo 10 a 15 por día) | No hay envío automático gratis ni legal a desconocidos |
| Respuestas del agente en conversaciones | **unas 1.000** (unas 50 por día), o sea 70 a 100 conversaciones | Cuota gratis de Groq: 100 solicitudes y 200.000 tokens por día por modelo |
| Demos agendadas con Google Meet | Sin límite técnico | Su tiempo. Recomiendo un tope semanal. |

Cuando haya ingresos, se puede pasar a búsqueda automática en Google Maps, IA de pago con más cuota, anuncios de WhatsApp, un dominio propio y bases de datos empresariales (sección 8).

### 2. Diagnóstico

**Viabilidad técnica: alta.** Cerca del 70 % ya existe en el proyecto:
- el cliente de IA (Groq) y el patrón de agentes con herramientas (los agentes de Caja y de Campaña);
- la base de conocimiento y el paso a humano del chat;
- el módulo Licencias y su asistente;
- el cron de Hostinger y la cola en base de datos.

Lo nuevo es el CRM, las fuentes de prospectos, la agenda y la página de Tendora.

**Viabilidad comercial: media, y no depende de la tecnología.** Lo que más frena hoy:
1. **No hay oferta escrita** (planes, precios, qué incluye, tiempos de montaje). Sin oferta, ningún agente vende.
2. **Un solo caso real** (TOCLEX) y un producto nuevo: la confianza se gana con la demo en vivo y con videos cortos.
3. **Su tiempo**: usted aprueba los envíos, hace las demos y monta cada licencia a mano en Hostinger. Ese es el cuello de botella, no la IA.

**Riesgos:**

| Riesgo | Nivel | Cómo se controla |
|---|---|---|
| Legal: datos de personas naturales (Ley 1581) | Medio | Solo datos de contacto que el negocio publicó para que le escriban, origen registrado, baja inmediata, política de datos publicada, revisión de un abogado antes del primer envío |
| Bloqueo del número de WhatsApp por mensajes en frío | Medio-alto si se abusa | Envío manual, pocos por día, solo a negocios con WhatsApp comercial publicado, y nunca el número de TOCLEX |
| Correo a spam | Medio | 20 por día como máximo, correos 1 a 1, baja de un clic, SPF, DKIM y DMARC |
| La cuota gratis de IA cambia o se acaba | Medio | Los textos que se le pasan a la IA son cortos; si falla, el agente deja el borrador para usted en vez de fallar; Groq se puede reemplazar por otro proveedor gratis |
| Construir antes de validar el mensaje | Alto | **Fase 0 sin código**: probar el mensaje con 50 contactos reales antes de construir la app |

**Resultado realista del primer mes.** Esto es un escenario para planear, no un dato: las tasas son supuestos que hay que medir.
- Si sale un mes de contacto activo con 200 a 300 negocios bien elegidos y mensajes personalizados, y responde entre el 5 % y el 10 %, habrá **10 a 30 conversaciones**.
- Si un tercio de esas acepta la demo, habrá **3 a 10 demos**.
- **La primera venta es posible pero no segura** en el mes uno: los negocios piden tiempo, y el primer mes sirve sobre todo para saber qué mensaje, qué segmento y qué objeciones funcionan.
- Ojo: construir la fase 1 toma de 3 a 4 semanas. Por eso propongo arrancar la **fase 0** (sin código, gratis) **ya**: así el primer mes cuenta desde hoy y no desde que termine la app.

### 3. Fuentes de prospectos

#### 3.1 Fuentes gratis (principales)

| # | Fuente | Qué dato da | Cómo se obtiene | Límite | Legal |
|---|---|---|---|---|---|
| 1 | **Página de Tendora** con formulario, video y «Agendar demo» | Nombre, negocio, WhatsApp o correo, qué vende, **con autorización** | Llegan solos. La página vive en el Hostinger actual. | Ninguno | Limpio: autorizan en el formulario |
| 2 | **«Tienda hecha con Tendora»** en el pie de TOCLEX y de la demo; **referidos** de clientes y conocidos | Contacto que ya viene con confianza | Enlace a la página de Tendora; botón «Recomendar» | Ninguno | Limpio |
| 3 | **Su red**: contactos, proveedores de DTF y de tela, talleres, grupos de emprendedores | Contacto directo | Importar CSV o crear a mano | Ninguno | Avisar de dónde salió el dato |
| 4 | **Instagram** (búsqueda manual) | Usuario, rubro, seguidores, si vende por DM, enlace en la bio (web o WhatsApp) | Usted o el agente de Claude Code buscan por hashtags y palabras (#marcacolombiana, #ropapersonalizada, #estampadosdtf, #uniformes + ciudad) y por cuentas parecidas a TOCLEX. Se pega el usuario en la app. | Manual, unos 20 a 40 por hora | Dato que el negocio publica para vender. No usar robots que copien Instagram: lo prohíben sus términos. |
| 5 | **Instagram Business Discovery** (API gratis de Meta) | Seguidores y número de publicaciones de una cuenta de empresa, sabiendo su usuario | La app la consulta con la cuenta de Instagram de Tendora (fase 2, cuando Meta esté conectado) | Límite general de la plataforma de Meta | Uso permitido por Meta |
| 6 | **Google Maps** (consulta manual en el navegador) | Que el negocio existe, su dirección, su web e Instagram | Usted o el agente miran la ficha y guardan **solo** la web o el Instagram del negocio y un enlace a la ficha | Manual | Mirar es libre. No copiar en masa el contenido de Google. |
| 7 | **OpenStreetMap** (API Overpass, gratis) | Tiendas de ropa, sastrerías, mercerías y talleres con nombre y a veces teléfono, web y horario | La app consulta por ciudad y tipo de negocio, en lotes | Uso razonable (unas 10.000 consultas al día para todos; la app usaría menos de 50) | Licencia abierta ODbL: se puede usar comercialmente. Uso interno sin publicar = sin obligación de crédito. **La cobertura en Colombia es irregular: verificar por ciudad.** |
| 8 | **Búsqueda web** con el agente de Claude Code (su suscripción actual) | Listas de marcas por ciudad, tiendas que ya usan Shopify, Wix o Tiendanube (candidatas a cambiarse), expositores de ferias, notas de prensa sobre emprendimientos de moda | En sesión local: «busquemos prospectos en Barranquilla». El agente investiga, revisa la web de cada negocio y entrega un CSV con la fuente de cada dato, que usted importa. | Los límites de su plan de Claude **(verificar)** | Solo datos públicos de contacto comercial; respetar los términos de cada sitio |
| 9 | **Listas de expositores de ferias** (de moda, textiles y emprendimiento, nacionales y locales) | Marca, rubro, a veces web e Instagram | Están publicadas en la web de cada feria; las lee el agente de Claude Code | Manual | Dato publicado por el expositor. Revisar los términos de cada feria **(verificar)**. |
| 10 | **Marketplaces y redes**: vendedores de ropa en Mercado Libre, páginas y grupos de Facebook de emprendedores | Marca y tienda; muestra que ya venden en línea | Manual | Manual | Escribir solo por el canal que el negocio ofrece; no hacer spam en grupos |
| 11 | **RUES** (registro de las cámaras de comercio, consulta gratis) | Que la empresa existe y está activa, su NIT y su actividad | Consulta 1 a 1 en rues.org.co | Una por una | Sirve para **confirmar**, no para sacar contactos en masa **(verificar con la SIC antes de usarlo para mercadeo)** |
| 12 | **Datos abiertos** (por ejemplo, Dinámica Empresarial de Bogotá) | Solo conteos de empresas por actividad y zona | Descarga | — | Libre. Sirve para elegir ciudades, no para contactar a nadie. |
| 13 | **Contenido propio de Tendora** en Instagram, TikTok y estados de WhatsApp | Prospectos que llegan solos | Publicar 2 o 3 veces por semana sobre lo que logra TOCLEX con Tendora | Su tiempo | Limpio |

**Orden recomendado:** primero 3 y 2 (su red y referidos: arrancan hoy), luego 4, 6 y 8 (investigación asistida, que es la fuente que más volumen da gratis), luego 1 y 13 (llegan solos, de forma creciente), y 7 y 9 para completar. La 5 entra en la fase 2.

**Qué no hacer nunca:** comprar bases de datos, usar robots que copien Google Maps, Instagram, Facebook o LinkedIn, ni escribir en masa por WhatsApp a números sacados de internet.

#### 3.2 Alternativas de pago (cuando haya ingresos)

| Alternativa | Costo verificado | Ventaja frente a lo gratis |
|---|---|---|
| **Google Places API** (búsqueda automática en Maps) | Búsqueda con nombre: 5.000 gratis al mes y luego USD 32 por cada 1.000. Teléfono y web (nivel Enterprise): 1.000 gratis al mes y luego USD 35 por cada 1.000. **Pide tarjeta registrada**, aunque no se pase de la cuota. | Mucha más cobertura que OpenStreetMap y búsqueda automática por ciudad. Solo deja guardar el identificador del lugar, no los datos. |
| **Bases empresariales de la Cámara de Comercio de Bogotá** | Producto de pago, se cotiza | Filtros por actividad, tamaño y ciudad |
| **API de búsqueda web (Brave)** | Créditos de USD 5 al mes incluidos (unas 1.000 búsquedas), con tarjeta | Búsqueda automática dentro de la app, sin depender de Claude Code |
| **Anuncios de Meta que abren WhatsApp** | La pauta que usted decida | El cliente escribe primero (legal), y esa conversación sale gratis por 72 horas |

Fuentes: [Precios de Google Maps Platform](https://developers.google.com/maps/billing-and-pricing/pricing) · [Places: qué campos cobra cada nivel](https://developers.google.com/maps/documentation/places/web-service/data-fields) · [Términos de Places: qué se puede guardar](https://cloud.google.com/maps-platform/terms/maps-service-terms) · [Overpass API: uso razonable](https://wiki.openstreetmap.org/wiki/Overpass_API) · [Licencia ODbL: uso comercial y crédito](https://osmfoundation.org/wiki/Licence_and_Legal_FAQ) · [Guía de crédito de OSM](https://osmfoundation.org/wiki/Attribution) · [Instagram Business Discovery](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery) · [Bases de datos de la CCB](https://www.ccb.org.co/empresarial/apoyo-sostenibilidad-empresarial/bases-de-datos-empresariales) · [Datos abiertos de Bogotá: Dinámica Empresarial](https://datosabiertos.bogota.gov.co/en/dataset/dinamica-empresarial-bogota/resource/170b171a-19bb-46ca-83e8-3074fe7d74be) · [Brave Search API](https://brave.com/api) · [Google Custom Search cerrada a clientes nuevos (Brave)](https://brave.com/learn/google-api-shutdown/) · [Comparativa de APIs de búsqueda (Firecrawl)](https://www.firecrawl.dev/blog/brave-search-api-alternatives)

### 4. Lo que cuestiono

| # | Supuesto | Lo que veo | Lo que propongo |
|---|---|---|---|
| 1 | «Que busque clientes constantemente» | El hosting compartido no tiene procesos que corran siempre, la IA gratis tiene una cuota diaria y usted no alcanza a atender una búsqueda infinita | **Lotes con meta diaria**: 20 a 30 investigados y 10 a 20 contactos aprobados al día |
| 2 | «Que el agente les escriba» | WhatsApp **prohíbe** escribir por su API a quien no dio permiso. Un mensaje en frío desde su número puede hacer que lo **bloqueen** si lo reportan. Instagram y Messenger por API solo dejan *responder*. | Primer contacto por **correo 1 a 1**, o un mensaje que **usted** manda con el enlace wa.me o el DM, usando el texto que dejó listo el agente. Automático solo con quien escribió primero. |
| 3 | «Datos de cualquier negocio» | Según la SIC, la Ley 1581 **no cubre** los datos corporativos de una empresa (correo institucional, teléfono de la empresa). Pero **sí cubre** a las personas naturales, y muchas pymes son una persona con un negocio a su nombre. | Guardar solo lo necesario y su origen, política de datos de Tendora publicada, baja inmediata, lista de «no contactar» que nunca se borra. Nunca comprar bases. |
| 4 | «Sacar los datos de Google Maps» | Los términos de Google no dejan armar una base propia con su contenido (solo guardar el identificador del lugar), y la API pide tarjeta | Gratis: mirar Maps a mano y guardar la web o el Instagram del propio negocio; OpenStreetMap para listas. La API, cuando haya ingresos. |
| 5 | «Que se adapte a todo tipo de cliente» | El producto es fuerte en **ropa, personalización y confección** (personalizador 3D, colecciones, Fábrica, DTF). A una ferretería le sobra la mitad. | Empezar por **un segmento** (marcas de ropa pequeñas y estampadoras/DTF), con **perfiles por tipo de negocio**. Abrir otros segmentos después, con datos. |
| 6 | «Que tenga toda la información» | **No hay planes ni precios escritos.** Un agente que inventa es peor que uno que no responde. | Responde **solo** con la base de conocimiento; si no sabe, lo dice y le pasa la pregunta a usted. |
| 7 | La misma IA de TOCLEX | La cuota gratis de Groq es **por cuenta**. Si Tendora usa la cuenta de TOCLEX, le quita cuota al asistente que vende en la tienda. | **Una cuenta gratis de Groq aparte para Tendora**, que es otro negocio, en Conexiones → Cuentas de IA |
| 8 | Agente potente igual a modelo grande | Con la cuota gratis (8.000 tokens por minuto) no cabe todo el manual en cada mensaje | El agente busca solo las 3 a 5 fichas de conocimiento que tocan la pregunta. La investigación pesada la hace el agente de Claude Code en su computador. |
| 9 | Construir primero | Se pueden gastar 4 semanas construyendo y descubrir que el mensaje no funciona | **Fase 0 sin código**: 50 contactos con una hoja de cálculo y el agente de Claude Code, para probar el mensaje y las objeciones |
| 10 | Capacidad de entrega | Cada licencia nueva se monta a mano en Hostinger | Tope de demos por semana y medir el tiempo de montaje |
| 11 | Marca y dominio | La principal es toclex.com, la tienda de ropa. Vender software desde ese dominio confunde y expone el correo de la tienda. | Gratis: subdominio `vexa.toclex.com` y un buzón aparte en él. Dominio propio cuando haya ingresos. |
| 12 | Dónde se guardan los datos | En la base de TOCLEX los vería el Administrador de TOCLEX | En la **base central de la plataforma** (la del registro de licencias) |
| 13 | Horarios | La Ley 2300 de 2023 limita los horarios del contacto comercial con consumidores. En B2B su alcance es discutible, pero el dueño de una pyme se siente consumidor. | Enviar solo de lunes a viernes de 7:00 a 19:00 y los sábados en la mañana; nunca domingos ni festivos; **máximo 2 seguimientos**; **un solo canal por semana y un mensaje al día por negocio** (`ContactPaceService`; el art. 3 lo dice para cobranza, se aplica también aquí por prudencia) |

Fuentes: [Ley 1581 de 2012](https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=49981) · [SIC: datos de personas jurídicas (Concepto 13-230237)](https://sedeelectronica.sic.gov.co/sites/default/files/normatividad/Concepto_13-230237.pdf) · [WhatsApp: opt-in obligatorio](https://developers.facebook.com/documentation/business-messaging/whatsapp/getting-opt-in) · [Política de mensajería de WhatsApp Business](https://business.whatsapp.com/policy) · [Ley 2300 de 2023 (Forvis Mazars)](https://www.forvismazars.com/co/es/acerca-de-nosotros/noticias-publicaciones-y-media/nuestras-publicaciones/actualidad-juridica-y-tributaria/2024/conozca-la-ley-2300-de-2023) · [Horarios de la Ley 2300 (Blu Radio)](https://lakalle.bluradio.com/sociedad/informacion-de-servicio/ley-dejen-de-fregar-conoce-los-horarios-en-los-que-los-bancos-no-pueden-llamarte-so35) · [Límites gratis de Groq](https://console.groq.com/docs/rate-limits)

> **Legal:** antes del primer envío, que un abogado revise la política de tratamiento de datos de Tendora y el texto del primer correo. Confirme también si Tendora debe inscribirse en el Registro Nacional de Bases de Datos de la SIC (por lo que se sabe, solo aplica a empresas con activos grandes: **verificar**). Este documento no reemplaza esa asesoría.

### 5. El agente comercial

**Qué hace solo:**
- Investiga cada negocio (su web, la ficha que usted pegó, OpenStreetMap), llena la ficha y le pone puntaje.
- Escribe el primer mensaje y 2 seguimientos según el tipo de negocio y lo que vio en la ficha.
- Responde en el chat de la página de Tendora y, en la fase 2, por correo y por WhatsApp cuando el cliente escribió primero.
- Manda el video o el recurso que corresponde.
- Ofrece horarios libres, crea la cita con Meet y manda los recordatorios.
- Mueve las etapas, crea tareas y deja todo registrado.

**Qué nunca hace solo:**
- El primer contacto con alguien que no ha escrito.
- Precios especiales o descuentos.
- Prometer funciones que no existen (las anota como pedido).
- Hablar de contrato o de facturación, o atender a un cliente molesto: en esos casos **pasa a humano** y le avisa a usted.

**Cómo se entrena (sin programar):**
1. **Base de conocimiento**: qué es Tendora, cada app y sus funciones (sección 9), planes y precios, montaje y tiempos, dominios, pagos, envíos, IA incluida, soporte, contrato, preguntas frecuentes, **objeciones** («ya uso Shopify», «es caro», «no sé de tecnología», «yo vendo solo por WhatsApp») y casos (TOCLEX).
2. **Perfiles por tipo de negocio** (marca de ropa, estampadora/DTF, uniformes, taller de confección, tienda general): su dolor, qué mostrar primero, qué video usar, qué no prometer y un mensaje de ejemplo.
3. **Biblioteca de recursos** con etiquetas.
4. **Aprende de usted**: usted marca respuestas buenas y malas y corrige; las corregidas pasan a ser ejemplos. Cada semana sale la lista de **preguntas sin respuesta**.
5. **Tono**: cercano, claro y en español de Colombia. Se presenta como asistente virtual de Tendora.

**Puntaje (0 a 100):**
- **Encaje**, hasta 50 puntos: segmento, que venda productos físicos, que tenga Instagram activo, que venda por DM sin tienda propia o con una tienda pobre, ciudad.
- **Interés**, hasta 40: respondió, abrió el enlace, vio el video, pidió precio.
- **Momento**, hasta 10: tiene un lanzamiento cerca, es temporada, se queja de su plataforma actual.

**IA gratis y cuánto alcanza:**
- **Groq, capa gratis**, el proveedor que el proyecto ya usa. Límites oficiales por modelo: **10 solicitudes por minuto, 100 por día, 8.000 tokens por minuto y 200.000 por día**. Como los límites son por modelo, se reparten tres:
  - `openai/gpt-oss-120b` conversa;
  - `openai/gpt-oss-20b` investiga y redacta;
  - `qwen/qwen3.8-27b` queda de respaldo.
- Con mensajes compactos (unos 4.000 tokens por respuesta) alcanza para **unas 50 respuestas al día** y **20 a 30 investigaciones al día**.
- Si la cuota se agota, el agente no falla: deja el borrador o la pregunta en «Hoy» para usted.
- **Agente de Claude Code** (su suscripción actual): hace la investigación profunda en su computador y los textos difíciles, y entrega un CSV con fuentes. No es un costo nuevo.
- Respaldo gratis posible: la capa gratis de Gemini. Sus límites cambian seguido y en la capa gratis los datos pueden usarse para mejorar los productos de Google **(verificar)**: no conviene pasarle datos personales.
- **Cuando haya ingresos:** el plan de pago de Groq cuesta USD 0,15 por millón de tokens de entrada y USD 0,60 por millón de salida. Hay un reporte de alza a USD 0,33 y 0,71 **(verificar)**. Con eso, una conversación completa de venta sale por unos USD 0,02 a 0,035.

Fuentes: [Límites de Groq](https://console.groq.com/docs/rate-limits) · [Precios de Groq para gpt-oss](https://groq.com/blog/day-zero-support-for-openai-open-models) · [Alza reportada (PricingSaaS)](https://pricingsaas.com/news/article/groq-raised-gpt-oss-120b-and-20b-token-prices) · [Límites de Gemini](https://ai.google.dev/gemini-api/docs/rate-limits)

### 6. El embudo (CRM)

```
Prospecto → Investigado → Contactado → Respondió → Interesado → Demo agendada → Demo hecha → Licencia creada
                                                                                      ↘ Perdido (con motivo)
Aparte: «No contactar» (pidió que no le escribieran; nunca vuelve a entrar)
```

- **Tablero** por etapas y **tabla** con filtros (ciudad, segmento, puntaje, origen, próxima tarea).
- **Ficha**: datos y su origen, investigación, conversación completa, tareas, notas, demo y recursos enviados.
- **«Hoy»**: a quién escribir, mensajes por aprobar, demos del día, preguntas sin respuesta.
- **Bandeja de aprobación** con «Enviar», «Editar» y «Descartar», también en lote. En WhatsApp, «Enviar» abre `wa.me` con el texto listo y usted lo manda desde su celular. En Instagram, copia el texto y abre el perfil.
- **Cierre**: «Crear licencia» abre el asistente de 4 pasos con los datos llenos y lo deja enlazado al prospecto.
- **Informe semanal**: investigados, contactados, respuestas, demos y ventas; qué canal, segmento y mensaje funcionan; motivos de pérdida.

### 7. Agenda: Google Calendar (gratis)

**Recomendación: página de reserva propia en Tendora, conectada a su Google Calendar.** La API de Calendar no tiene costo.
- Usted conecta su cuenta de Google una vez (Admin → Conexiones).
- Define días y horas de demo, duración, descanso entre demos y topes por día y por semana.
- El cliente elige un horario libre. Tendora revisa su calendario en ese momento, crea el evento **con Google Meet** y Google le manda la invitación al cliente.
- Recordatorios por correo 24 horas y 1 hora antes. Si el cliente cancela o mueve la cita en Google, el CRM se actualiza solo.
- El agente puede ofrecer los horarios dentro del chat.

**Por qué no Calendly o Cal.com:** con la página propia la cita queda unida al prospecto (se sabe qué mensaje la trajo), va con la marca de Tendora y no tiene mensualidad. **Plan B gratis** mientras se construye: la página de citas de Google Calendar o el plan gratis de Cal.com, con el enlace en la base de conocimiento. Las citas se marcan a mano en el CRM.

Fuentes: [Calendar API sin costo adicional](https://developers.google.com/workspace/calendar/api/guides/quota) · [Eventos con Google Meet](https://developers.google.com/workspace/calendar/api/guides/create-events) · [Precios de Cal.com](https://cal.com/pricing)

### 8. Recursos: videos y demo en vivo (gratis)

- **Biblioteca**: cada video (en YouTube como no listado, que es gratis, o en la Galería) lleva la función que muestra, el tipo de cliente, la etapa y un resumen.
- **Seis videos mínimos**, grabados con un grabador de pantalla gratis (por ejemplo OBS) o con la skill de videos en local, **sin gastar créditos de ElevenLabs**:
  1. Tendora en 60 segundos.
  2. Tu tienda con personalizador 3D.
  3. Vende por WhatsApp e Instagram con IA.
  4. Caja (POS) e inventario.
  5. Fábrica para confección.
  6. Así se monta tu tienda.
- **Demo en vivo**: demo.toclex.com («Agenord»), con un guion de recorrido para cada tipo de cliente.
- **Cómo los usa el agente**: un recurso por mensaje, el más corto que responde la pregunta. Si el cliente no lo abrió, no manda otro.

### 9. Lo que vende el agente: funciones reales (sacadas del código)

- **Tienda en línea**:
  - portada editable, catálogo con filtros, ficha con zoom, favoritos, carrito;
  - pagos (Wompi, Mercado Pago, transferencias), enlaces de pago, mis pedidos;
  - reseñas, cupones, anuncios, páginas de campaña, SEO y analíticas, textos legales;
  - envíos por zonas y por peso del empaque, envío gratis, compra mínima, días para cambios;
  - dominio propio o subdominio, temas de color.
- **Personalizador 3D**: el cliente diseña su prenda (plantillas, zonas, imágenes de diseño, modelos 3D, patronaje), con precio de personalización y colecciones.
- **Administración**: pedidos, despachos, pagos, productos y variantes, guías de tallas, inventario (insumos, movimientos, conteos, conversiones), compras (proveedores, órdenes, devoluciones), clientes, roles y permisos, etiquetas y códigos de barras.
- **Punto de venta**: caja, ventas, clientes, fiado, cierres, tickets, agente de caja por WhatsApp.
- **Social Media**: bandeja unificada (WhatsApp, Messenger, Instagram, chat web), asistente de IA que vende con el catálogo y pasa a humano, base de conocimiento, respuestas con IA en comentarios, campañas y calendario de publicaciones, estudio de contenido, galería, marca, venta desde el chat.
- **Fábrica**: referencias, órdenes de producción, procesos, talleres, insumos y bodegas, despachos, listas de precios, tasas de cambio, etiquetas, reportes.
- **Plataforma**: cada tienda con su base de datos aislada, rendimiento y monitoreo.

> Falta que usted lo escriba: planes, precios, qué incluye cada plan, tiempos de montaje, soporte, permanencia y los costos que paga el cliente aparte (dominio, pasarela, WhatsApp).

### 10. Fases

| Fase | Qué incluye | Trabajo* | Costo mensual |
|---|---|---|---|
| **0. Validar sin código** (arranca ya) | Escribir la oferta (planes y precios); política de datos; el agente de Claude Code arma 50 prospectos del segmento elegido con fuentes; usted manda 50 mensajes 1 a 1 (correo o WhatsApp manual) con el plan B de agenda; se anotan respuestas y objeciones en una hoja de cálculo | 1 a 2 semanas de su tiempo | **$0** |
| **1. App que consigue demos** | App Tendora con Licencias movido; CRM (tablero, ficha, tareas, notas, CSV, «no contactar»); base de conocimiento, perfiles y recursos (con seeder); agente investigador y redactor con Groq gratis; OpenStreetMap; bandeja de aprobación; correo 1 a 1 desde el buzón del hosting con baja de un clic; wa.me e Instagram para envío manual; página de Tendora en `vexa.toclex.com` con formulario, video y chat; reserva con Google Calendar y Meet; recordatorios por correo; «Hoy» e informe semanal | 3 a 4 semanas | **$0** |
| **2. Conversa sola (gratis con límites)** | El agente lee y responde el buzón de Tendora; WhatsApp de Tendora por la API de Meta solo para quien escribe primero (1.000 mensajes de servicio gratis al mes por número); Instagram Business Discovery; aprendizaje con respuestas marcadas; señales de interés (abrió el enlace, vio el video) | 2 a 3 semanas | **$0** (el número de WhatsApp necesita una línea propia: una SIM que ya tenga o una barata) |
| **Cuando haya ingresos** | Dominio propio de Tendora y correo profesional; Google Places API (automático, pide tarjeta); IA de pago con más cuota; anuncios Click-to-WhatsApp; plantillas de WhatsApp de marketing (cerca de COP 46 por mensaje entregado según un tercero, **verificar**); bases de la Cámara de Comercio; API de búsqueda web; demo personalizada con la marca del prospecto; referidos con comisión; cobro recurrente de licencias | Por definir | Según lo que se active |

\* Trabajo de desarrollo con Claude Code en sesiones como las actuales. Es una estimación.

**Fase 1, la lista concreta:**
1. La app Tendora en el selector, solo para el SuperAdmin y solo en la licencia principal.
2. Licencias movido a la app (la dirección vieja redirige).
3. Prospectos: crearlos a mano, importar CSV (lo que entregue el agente de Claude Code) y buscar en OpenStreetMap.
4. Agente investigador: lee la web del negocio y llena la ficha y el puntaje.
5. Agente redactor: primer mensaje y 2 seguimientos, en correo, WhatsApp o Instagram.
6. Bandeja de aprobación, correo con baja de un clic, wa.me.
7. Base de conocimiento, perfiles y recursos cargados por seeder.
8. Página de Tendora con formulario (con autorización de datos), video y chat con el agente.
9. Reserva con Google Calendar y Meet, y recordatorios.
10. «Hoy» e informe semanal.

Fuentes: [WhatsApp: precios y mensajes de servicio gratis](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing) · [Tarifa de marketing en Colombia (useinvent, tercero)](https://www.useinvent.com/es/whatsapp-pricing/colombia) · [Límites del correo de Hostinger](https://www.hostinger.com/support/4625828-parameters-and-limits-of-hostinger-email)

### 11. Lo que decide usted (solo negocio)

1. **La oferta**: planes (qué apps trae cada uno), precio de montaje, mensualidad o anualidad, permanencia, si hay prueba gratis.
2. **El primer segmento**: recomiendo marcas de ropa pequeñas y estampadoras/DTF.
3. **Las ciudades** para empezar.
4. **El presupuesto**: $0 por ahora. ¿A partir de qué ingreso se activa lo de pago, y qué primero? Recomiendo este orden: dominio propio, luego anuncios de WhatsApp, luego Places.
5. **Las cuentas**: una cuenta de Google para la agenda; un buzón de ventas; un número de WhatsApp para Tendora (**nunca el de TOCLEX**); un Instagram de Tendora; una cuenta gratis de Groq solo para Tendora.
6. **Su agenda de demos**: días, horas y tope por semana.
7. **Quién factura** y cómo se cobra.
8. **La meta diaria**: cuántos contactos aprueba al día.
9. **El nombre del agente**, por ejemplo «Sofía de Tendora». Recomiendo que diga que es un asistente virtual.

---

## Parte 2. Sección técnica

### 12. Arquitectura

#### 12.1 App nueva
- **Clave** `platform`, etiqueta «Tendora». En `web/src/theme/appTheme.ts`: `AppKey` suma `'platform'`, `APP_LABELS.platform = 'Tendora'` y `DEFAULT_APP_COLORS.platform = '#0891b2'` (cian). El color se ajusta en Apariencia y las vistas usan las clases `app-*`.
- **Rutas web**: `/platform` (Hoy), `/platform/prospects`, `/platform/prospects/:id`, `/platform/pipeline`, `/platform/approvals`, `/platform/knowledge`, `/platform/resources`, `/platform/agenda`, `/platform/reports`, `/platform/licenses` y `/platform/licenses/:id`. `/admin-panel/settings/licenses` redirige a `/platform/licenses`.
- **Navegación**: `web/src/components/platform/platformNav.ts`, con la forma de `adminNav.ts`. «Licencias» sale de `SETTINGS_NAV`.
- **Selector** (`AppSelectorPage.tsx`): la tarjeta aparece si `user.roleId === 1 && license.isDefault`. Si `GET /api/license/current` no expone `isDefault`, se agrega. Un `PlatformRoute` protege las rutas. Esto solo esconde la app: **la barrera real es la API**.
- Las vistas de `web/src/pages/admin/settings/licenses/*` se mueven a `web/src/pages/platform/licenses/` sin cambios. El estándar es `web/DESIGN_SYSTEM.md` con el kit `components/ui`, y las tablas llevan una sola acción por fila.

#### 12.2 Permisos (API)
- `routes/api/platform.php` con `->middleware(['auth:sanctum', 'admin', 'license.default'])`, como `routes/api/licenses.php`. `RequireDefaultLicense` corta con 403 en cualquier otra licencia, aunque el usuario sea SuperAdmin allá. Las licencias pasan a `/api/platform/licenses/*`, y `/api/licenses/*` queda como alias un tiempo.
- **Rutas públicas** (página de Tendora): `POST public/leads`, `GET public/slots`, `POST public/book`, `POST public/chat`, `GET public/unsubscribe/{token}`. Todas con `license.default`, `throttle` (por ejemplo 10 por minuto por IP), un campo trampa (honeypot) y la casilla de autorización obligatoria en el formulario.
- La página de Tendora se sirve en `vexa.toclex.com`: se agrega como dominio de la licencia por defecto y la web muestra la página de Tendora cuando el host coincide con `config('platform.host')`.
- Los comandos programados se registran **sin** `licenses:each` y abortan si `! LicenseContext::isDefault()`.

#### 12.3 Tablas en la base central (landlord)
**Decisión:** conexión `landlord`, migraciones en `api/database/migrations/landlord/`, prefijo `dist_` y modelos en `App\Models\Landlord\Distribution\*`.
- **Por qué:** son datos de la plataforma, no de TOCLEX. En la base de TOCLEX los vería su Administrador y saldrían en sus respaldos y exportaciones. Además, el cierre enlaza con `landlord_licenses` dentro de la misma base.
- **Riesgo:** la base central guarda credenciales de las otras bases. Mitigación: los servicios `Distribution` solo usan modelos `dist_*`, y una prueba de arquitectura prohíbe usar `Landlord\License` fuera del servicio de cierre.
- **Requisito:** la base central propia debe estar creada en producción. Hoy «Preparar el registro» sigue desactivado mientras falte (commit `da16dbf3`). Hostinger da varias bases MySQL en el plan, así que no tiene costo.
- **Descartada:** una tercera base solo para distribución. Más conexiones, respaldos y pasos de despliegue, para poco beneficio hoy.

| Tabla | Campos clave |
|---|---|
| `dist_segments` | slug, name, pains, pitch, showFirst (json), dontPromise, exampleMessage, isActive |
| `dist_prospects` | name, segmentId, city, stage, score, scoreDetail (json), source (`osm`, `csv`, `claude_code`, `form`, `referral`, `manual`, `instagram`), sourceDetail (URL), legalBasis, isNaturalPerson, website, instagram, osmId, mapsUrl, nextActionAt, lostReason, licenseId, doNotContact |
| `dist_contacts` | prospectId, type (email, whatsapp, instagram, phone), value, origin (URL donde se publicó), consentAt, consentText, optOutAt |
| `dist_research` | prospectId, summary, signals (json), sources (json), model, tokensIn, tokensOut |
| `dist_messages` | prospectId, channel, direction, status (`draft`, `approved`, `sent`, `manual_sent`, `received`, `failed`), body, resourceIds, approvedBy, sentAt, aiGenerated, rating, correctedBody |
| `dist_tasks` | prospectId, type, dueAt, doneAt, note, createdBy |
| `dist_demos` | prospectId, startsAt, endsAt, googleEventId, meetUrl, status, remindersSent (json) |
| `dist_knowledge` | category, title, content (fichas cortas, de 150 a 400 palabras), segmentIds, keywords, isActive, source (`manual`, `inventario`) |
| `dist_resources` | type, title, url, durationSec, featureTags, segmentIds, stage, description |
| `dist_unanswered` | prospectId, question, resolvedKnowledgeId |
| `dist_settings` | horarios de demo y de envío, topes, máximo de seguimientos, meta diaria, pesos del puntaje |
| `dist_connections` | provider (`google_calendar`, `smtp`, `imap`, `whatsapp`), account, tokens (cifrados con `Crypt`), scopes, status, lastCheckAt |
| `dist_suppressions` | valueHash (sha256 del correo o teléfono normalizado), reason. Nunca se borra y se revisa antes de cada envío e importación. |
| `dist_ai_usage` | date, model, requests, tokens. Cuenta lo usado del día para no pasarse de la cuota gratis. |

Columnas en camelCase, como `landlord_licenses`.

#### 12.4 Servicios (`api/app/Services/Distribution/`)
- **`ProspectService`**: alta, importación de CSV (deduplica por dominio, Instagram o teléfono y revisa `dist_suppressions`), etapas y `closeWithLicense()`, que llama a `LicenseService`.
- **`OsmDiscoveryService`**: consulta Overpass por área (ciudad) y etiquetas (`shop=clothes|tailor|fabric|sewing|boutique`, `craft=dressmaker|tailor`). Usa un User-Agent propio, máximo 1 consulta por minuto y guarda `osmId`.
- **`ResearchService`**: lee la web del negocio (`Http` con tiempo límite de 8 segundos, máximo 3 páginas, respeta robots.txt), extrae los contactos que el propio negocio publica (con la URL de origen) y resume y puntúa con `gpt-oss-20b`. La entrada se recorta a unos 3.000 tokens.
- **`ScoringService`**: reglas visibles con pesos en `dist_settings`.
- **`SalesAgent` + `SalesAgentTools`** en `Services/Ai/Staff/`, el patrón de `PosAgent` y `CampaignAgent`:
  - Herramientas: `buscar_conocimiento` (devuelve 3 a 5 fichas por palabras clave y segmento, sin vectores, para que funcione en hosting compartido), `ver_planes`, `elegir_recurso`, `ver_horarios`, `agendar_demo`, `crear_tarea`, `cambiar_etapa`, `registrar_pregunta_sin_respuesta`, `pasar_a_humano`, `marcar_no_contactar`.
  - Reglas en el prompt y comprobadas en código: no hay precios fuera de `ver_planes`, una pieza por mensaje, se presenta como asistente, y «no me escriban» o «stop» dispara `marcar_no_contactar`.
- **`AiQuotaService`**: antes de cada llamada revisa `dist_ai_usage` contra los límites gratis (configurables). Si no queda cuota, pasa al modelo de respaldo; si tampoco hay, deja la tarea en «Hoy». Usa la cuenta de Groq de Tendora, guardada en `AiCredentials` con un proveedor o etiqueta propios de la plataforma, separada de la de TOCLEX.
- **`OutreachService`**: el correo sale por SMTP del buzón `ventas@vexa.toclex.com` del hosting (100 por día en la capa gratis del hosting; la app se limita a 20), con los encabezados `List-Unsubscribe` y `List-Unsubscribe-Post`, solo en horario permitido, con pausa aleatoria entre envíos y revisando `dist_suppressions` justo antes de enviar. Para WhatsApp e Instagram solo arma el texto y el enlace `https://wa.me/<número>?text=<texto>`; el envío queda en `manual_sent` cuando usted lo confirma.
- **`CalendarService`**: OAuth de Google con scopes `calendar.events` y `calendar.freebusy`, `freeBusy`, `events.insert` con `conferenceDataVersion=1` y `hangoutsMeet`, `sendUpdates=all`, y sincronización de cambios con `syncToken`.
- **`DistributionReportService`**: el embudo y las conversiones.
- **Fase 2**: `InboxPollService` lee por IMAP el buzón de ventas (**verificar** que Hostinger tenga la extensión `imap` de PHP; si no, el respaldo es reenviar el correo a un webhook). El WhatsApp de Tendora reutiliza `Messaging/Channels/WhatsAppChannel` con un número propio de la plataforma y solo responde dentro de la ventana de servicio.

#### 12.5 Trabajos programados (Hostinger compartido)
El cron de cada minuto (`.builds/cron.sh` → `schedule:run`) y la cola `database` ya existen. Los lotes son chicos y terminan rápido, para no provocar 503 en LiteSpeed:

| Comando | Frecuencia | Lote |
|---|---|---|
| `dist:research` | cada 15 min, de 7 a 22 | 2 prospectos (con tope diario de 30) |
| `dist:osm-discover` | 1 vez al día, en la madrugada | 1 ciudad o etiqueta pendiente |
| `dist:send-approved` | cada 5 min, en horario permitido | 2 correos (con tope diario de 20) |
| `dist:followups` | cada hora, en horario | propone borradores; no envía solo |
| `dist:calendar-sync` | cada 15 min | cambios desde el `syncToken` |
| `dist:reminders` | cada 5 min | demos en 24 h y en 1 h |
| `dist:weekly-report` | lunes 7:00 (America/Bogota) | 1 correo |
| `dist:retention` | mensual | anonimiza los perdidos de más de 12 meses |

Todos llevan `withoutOverlapping()`, tiempo límite y registro en `storage/logs/distribucion-*.log`.

#### 12.6 Conexiones y credenciales
- Regla del dueño: todo se ve en **Admin → Conexiones**. Se agrega el grupo «Plataforma Tendora (solo licencia principal)» con Google Calendar, el correo de ventas (prueba de envío y comprobación de SPF, DKIM y DMARC por DNS), la cuenta de IA de Tendora con lo usado hoy frente a la cuota, y WhatsApp de Tendora (fase 2).
- `GOOGLE_OAUTH_CLIENT_ID` y `GOOGLE_OAUTH_CLIENT_SECRET` van en el `.env` del servidor. Los tokens y las contraseñas, cifrados con `Crypt` en `dist_connections`, nunca vuelven al navegador (solo los últimos 4 caracteres, como en `AiCredentialService`).
- **Importante:** el proyecto de Google Cloud debe estar en «In production». En «Testing», el token **vence a los 7 días** y la agenda deja de funcionar sin avisar. Como lo usa una sola cuenta, se acepta una vez el aviso de app no verificada. Además, Conexiones avisa si el token falla.
- La Calendar API y el proyecto de Google Cloud no piden tarjeta para este uso.

Fuentes: [Google: test users y vencimiento a los 7 días](https://support.google.com/cloud/answer/15549945) · [Requisitos de Gmail para remitentes](https://support.google.com/mail/answer/14229414) · [Límites de envío de Gmail personal (500 al día)](https://support.google.com/mail/answer/22839) · [Límites del correo de Hostinger](https://www.hostinger.com/support/4625828-parameters-and-limits-of-hostinger-email)

#### 12.7 Correo y reputación
- Buzón aparte en `vexa.toclex.com`, para que un mal día no afecte el correo de la tienda. Necesita SPF, DKIM y DMARC del subdominio.
- Calentamiento: 5 correos al día la primera semana, luego 10, 15 y 20.
- El dominio recién configurado tiene un límite menor los primeros 30 días (Hostinger).
- Cada correo va 1 a 1, con un solo enlace y baja de un clic, atendida al instante (Google pide máximo 48 horas).
- Alternativa gratis: el Gmail personal (500 envíos al día). Es peor para la marca y mezcla lo personal, así que no lo recomiendo.

#### 12.8 Datos personales (Ley 1581 y Decreto 1377)
- Política de tratamiento de datos de Tendora publicada, con responsable, finalidad, derechos y canal. Consultas en 10 días hábiles y reclamos en 15 (artículos 14 y 15).
- Autorización con casilla sin marcar en el formulario, guardando el texto y la fecha.
- El primer mensaje identifica a Tendora, dice de dónde salió el dato y ofrece la baja.
- Con `isNaturalPerson`, solo se usan los contactos que el negocio publicó con fin comercial.
- Retención de 12 meses para los perdidos o sin respuesta. Exportar o borrar a pedido (patrón de `Services/Privacy/PrivacyService`).

#### 12.9 Pruebas obligatorias
- 403 en `platform/*` desde una licencia que no sea la principal y para cualquier rol distinto de SuperAdmin.
- No se envía nada a `dist_suppressions`, ni fuera de horario, ni sin aprobación.
- No se pasa de la cuota gratis: `AiQuotaService` cambia de modelo o deja la tarea pendiente.
- El agente no da precios que no estén en `ver_planes` (prueba con `MockAiAssistant`).
- La reserva no cruza citas (freeBusy simulado) y respeta los topes.

### 13. Agente permanente de Claude Code

**Sí conviene:** `C:\Users\Kondory\.claude\agents\comercial-vexa.md` (no se crea todavía; va con la fase 0). Hoy no existe ninguno para Tendora. En la versión gratis, este agente es **la pieza más potente**: hace con su suscripción actual la investigación que en una versión de pago harían Places o una API de búsqueda.

Tareas:
1. **Prospectar** (fase 0 en adelante): «busquemos 30 prospectos de DTF en Cartagena». Busca en la web e Instagram público, revisa cada sitio y entrega un CSV con nombre, ciudad, segmento, web, Instagram, el contacto publicado y **la URL de origen de cada dato**, listo para importar. Nunca usa robots contra sitios que lo prohíben.
2. **Mantener al día el inventario de funciones**: lee el `git log` de `api/` y `web/` y prepara las fichas de `dist_knowledge` como seeder en el repo (usted corre Artisan).
3. **Auditar las conversaciones** del agente de la app y proponer correcciones y objeciones nuevas.
4. **Afinar perfiles y mensajes** según lo que convierte.
5. **Guiones** de los videos de demo y del recorrido en vivo.
6. **Informe semanal** del embudo con recomendaciones.

Reglas del archivo: cuestionar todo («Lo que cuestiono»), no enviar mensajes a nadie, no gastar dinero ni créditos, no tocar el código de la app (entrega propuestas que aplica la sesión principal) y respetar la Ley 1581.

El agente de la app conversa y vende. El de Claude Code busca, investiga y lo mantiene bien entrenado.
