# Auditoría de seguridad y datos personales — Vexa Marketplace (TOCLEX)

- Fecha: 2026-12-23
- Alcance: API Laravel 12 (`api/`), front React 19 (`web/`), producción `https://toclex.com` y `https://api.toclex.com` (solo GET pasivos).
- Marco: OWASP Top 10 (2021), OWASP ASVS 4.0, ISO/IEC 27001:2022 Anexo A, Ley 1581 de 2012 y Decreto 1377 de 2013 (compilado en el Decreto 1074 de 2015, cap. 25).
- Pruebas: PHPUnit sobre SQLite en memoria. No se tocó la base de producción ni se hicieron escrituras contra producción.

## 1. Resumen

**Puntaje: 68 / 100.** La base es buena: el aislamiento entre clientes (IDOR), el control de roles en el panel de usuarios, los pagos, los webhooks, la validación de subidas y la revocación de tokens funcionan y tienen pruebas. Bajan el puntaje cuatro cosas: un empleado puede quedarse con la cuenta de un cliente, hay escrituras protegidas con permisos de lectura, el limitador de peticiones se salta, y falta el cumplimiento de la Ley 1581: autorización, prueba del consentimiento, derechos del titular y bitácora.

| Severidad | Cantidad |
|---|---|
| Crítico | 0 |
| Alto | 3 |
| Medio | 8 |
| Bajo | 6 |

**Qué se probó:** todos los caminos que crean o modifican un usuario: registro, panel `/users`, cambio de correo, olvido y reset de contraseña, desactivación, cambio de rol, comando `user:superadmin`, chat web que liga un contacto a una cuenta, POS y venta por chat. También: la minimización de datos en todas las rutas públicas, los logs, las subidas (PHP renombrado, políglota GIF+PHP, SVG con script, MIME falso, `../`, más de 10 MB, EXIF), las escrituras con permisos `*.view`, la bitácora, las dependencias (`composer audit`, `npm audit --omit=dev`), los secretos en git y producción en modo pasivo (cabeceras, `/.env`, `/.git/HEAD`, `composer.json`, `/api/doc`, `.map`, CORS y `/api/health`).

**Qué no se probó (sin verificar):** el contenido real de la política de privacidad publicada en producción (no se leyó para no salir de los GET permitidos). Tampoco la configuración de logs y de `APP_DEBUG` en el `.env` de Hostinger, si hay un proxy delante de LiteSpeed (cambia el alcance de M1), el login social (no existe en el código), ni la subida multipart en Windows (se probó la misma lógica `ImageUploadService::store()` por `/uploads/base64`).

## 2. Hallazgos

### ALTO

#### A1. Un empleado con `users.view` toma la cuenta de cualquier cliente cambiándole el correo
- **Quién:** empleado con rol Administrador (tiene `users.view`) o cualquier rol al que se le dé ese permiso.
- **Evidencia:** `api/app/Services/Users/UserAdminService.php:121-126` asigna `$user->email = $email` sin confirmación del titular, sin aviso al correo anterior y sin cerrar sus sesiones. La prueba `UserProvisioningTest::test_un_empleado_no_puede_tomar_la_cuenta_de_un_cliente_cambiandole_el_correo` **falla**: el correo pasa de `'cliente@vexa.com'` a `'atacante@evil.test'`.
- **Impacto:** el empleado cambia el correo y luego pide "olvidé mi contraseña" con el correo nuevo. Así entra a la cuenta: ve pedidos, direcciones, cédula y teléfono, y puede comprar o cancelar a nombre del cliente. El titular no se entera.
- **Corrección:** en `UserAdminService::update()`, si el actor no es SuperAdmin, rechazar el cambio de `email` con un 403, o enviarlo por `EmailChangeService::request()` para que el titular lo confirme desde su correo. Cuando el SuperAdmin cambie el correo: `$user->tokens()->delete()`, aviso al correo anterior y registro en la bitácora (M4).
- **Control:** OWASP A01; ASVS V4.1.3 y V2.5.x; ISO A.5.15, A.8.2, A.5.17; Ley 1581 art. 4 lit. g (seguridad) y art. 17 lit. d.

#### A2. Escrituras del panel con permisos de solo lectura (`*.view`), ya conocido
- **Quién:** empleados. El Administrador tiene `payments.view`, `users.view`, `discounts.view` y `reviews.view`. El Cajero tiene `products.view`.
- **Evidencia:** 192 rutas POST/PUT/PATCH/DELETE (el conteo de hoy daba 194) usan solo `permission:*.view`. Las más delicadas:
  - `POST /payments/{id}/refund|verify|cancel` y `PATCH /payments/{id}/admin` con `payments.view` (`routes/api/orders-payments.php:67-76`).
  - `PATCH /orders/{id}/status` con `orders.view`.
  - `POST/PUT/DELETE /users` con `users.view`.
  - `POST/PUT/DELETE /discounts` con `discounts.view`.
  - `PATCH /reviews/admin/{id}/moderate` y `DELETE /reviews/admin/{id}` con `reviews.view`.
  - 6 rutas `/barcodes/*` con `products.view`.
  - Por módulo: `manufacturing.catalogs.view` 37, `models3d.view` 19, `manufacturing.orders.view` 18, `inputs.view` 17, `templates.view` 14, `conversions.view` 12, y otras.

  Pruebas que **fallan**: `EmployeeWritesAuditTest::test_con_permiso_de_lectura_de_pagos_no_se_reembolsa` (responde 200) y `::test_con_permiso_de_lectura_de_productos_no_se_reasignan_codigos_de_barras` (el Cajero reescribe los códigos de barras de todo el catálogo, 200).
- **Impacto:** un empleado de solo consulta reembolsa o aprueba pagos, crea cupones, cambia estados de pedidos y borra reseñas.
- **Corrección:** crear permisos de escritura (`payments.manage`, `orders.edit`, `users.edit`, `discounts.edit`, `reviews.moderate`, `barcodes.edit`, …) y cambiar el middleware de cada ruta de escritura. Con una migración de datos se le dan al rol Administrador los que deba tener. Luego, una prueba que recorra `route:list` y falle si una ruta de escritura solo pide un permiso `*.view`.
- **Control:** OWASP A01; ASVS V4.1.3 y V4.2.1; ISO A.5.15, A.8.2, A.8.3.

#### A3. Sin autorización del tratamiento de datos ni prueba del consentimiento (Ley 1581)
- **Quién:** afecta a todo titular; la responsabilidad legal es de la tienda.
- **Evidencia:**
  - `api/app/Http/Controllers/AuthController.php:25-30`: el registro valida solo email, password, name y phone. Crea la cuenta sin autorización. `PersonalDataPrivacyTest::test_el_registro_exige_la_autorizacion_de_tratamiento_de_datos` **falla** (201).
  - `web/src/components/auth/LoginModal.tsx` y `web/src/pages/CheckoutPage.tsx` no tienen casilla de autorización ni enlace a la política (búsqueda de "privacidad|tratamiento|acepto|términos" sin resultados).
  - No hay tabla ni columnas para la prueba del consentimiento: `PersonalDataPrivacyTest::test_existe_donde_guardar_la_prueba_de_la_autorizacion` **falla**.
  - El banner de cookies (`web/src/components/analytics/AnalyticsProvider.tsx:52-98`) guarda la elección solo en `localStorage` (`web/src/lib/analytics.ts:115`). El servidor no conserva esa prueba.
  - El POS (`POSService::upsertPOSCustomer`, `POSService.php:509-540`) guarda cédula, correo y teléfono sin registrar la autorización.
- **Impacto:** incumple el art. 9 (autorización previa, expresa e informada) y el art. 17 lit. b (conservar copia de la autorización) de la Ley 1581, y los arts. 5 a 7 del Decreto 1377. Es sancionable por la SIC (art. 23: multas de hasta 2.000 SMMLV).
- **Corrección:**
  1. Crear la tabla `data_consents` (`userId` nulo, `email`, `purpose` [`registro`, `checkout`, `marketing`, `pos`, `webchat`], `policyVersion`, `acceptedAt`, `ip`, `userAgent`, `channel`, `revokedAt`) con su migración y un `ConsentService`.
  2. En `register`, en `OrderController@store` y en `webchat/start`, exigir `acceptPrivacy: accepted` y `policyVersion`, y guardar la fila.
  3. En el front, añadir una casilla sin marcar con enlace a `/legal/privacy` en el registro, el checkout y el chat. En el POS, un check "el cliente autorizó" y un aviso impreso.
  4. Pedir el consentimiento de marketing aparte (opcional).
- **Control:** Ley 1581 arts. 4 lit. c, 9, 12 y 17 lit. b; Decreto 1377 arts. 5-7; ISO A.5.34; ASVS V8.3.1.

### MEDIO

#### M1. El límite de peticiones se salta cambiando `X-Forwarded-For`
- **Quién:** externo (bot).
- **Evidencia:** `api/bootstrap/app.php:28` tiene `trustProxies(at: '*')` y los limitadores usan `$r->ip()` (`api/app/Providers/AppServiceProvider.php`, `configureRateLimiting`). `UserProvisioningTest::test_el_limite_de_registro_no_se_salta_cambiando_x_forwarded_for` **falla**: 8 registros seguidos dan `201,201,201,201,201,201,201,201` y nunca llega el 429 (el límite es 5/min).
- **Impacto:** cuentas falsas masivas, spam de correos de recuperación, enumeración de cupones y abuso del chat con IA (que cuesta dinero). En el login el límite por email (5/min) sigue funcionando, pero se puede probar una misma contraseña contra muchos correos (*password spraying*).
- **Corrección:** confiar solo en el proxy real de Hostinger (`trustProxies(at: ['IP/rango del CDN'])`), o leer la IP de la cabecera que ponga el CDN si es fiable. Añadir límites globales por ruta además de los de IP. Actualizar `symfony/http-foundation` (ver M6).
- **Control:** OWASP A04/A07; ASVS V2.2.1, V11.1.4 y V13.2.x; ISO A.8.26.

#### M2. Un visitante del chat web se hace pasar por un cliente registrado
- **Quién:** visitante sin sesión que conozca el correo de un cliente.
- **Evidencia:** `api/app/Services/MessagingService.php:343-352`. Si el correo que se escribe en el widget ya existe en `contacts`, se reutiliza ese contacto, aunque tenga `userId` (cuenta de un cliente), y se le pisan el nombre y el teléfono. `UserProvisioningTest::test_un_visitante_no_se_hace_pasar_por_un_cliente_en_el_chat_web` **falla**: el contacto de la cuenta queda con el nombre `'Atacante'`.
- **Impacto:** la bandeja muestra al atacante como si fuera el cliente. Una venta por chat (`ChatSaleService.php:108,115,206`) crea o modifica el pedido en la cuenta de la víctima con `contact->userId`. Además se corrompen sus datos de contacto (integridad, Ley 1581 art. 4 lit. d).
- **Corrección:** en `upsertWebContact`, si no hay sesión y el contacto encontrado tiene `userId`, crear un contacto nuevo sin enlazar y sin tocar el existente. Ligar a la cuenta solo con la sesión Sanctum (como ya hace `linkWebUser`).
- **Control:** OWASP A01/A04; ASVS V4.2.1; ISO A.5.15 y A.5.34.

#### M3. El titular no puede ejercer sus derechos y el borrado de un cliente revienta
- **Quién:** afecta a todo titular; la responsabilidad es de la tienda.
- **Evidencia:**
  - No hay rutas para descargar los datos propios ni para pedir la supresión o revocar la autorización. `PersonalDataPrivacyTest::test_el_titular_puede_descargar_sus_datos_y_pedir_la_supresion` **falla**.
  - El borrado desde el panel de un cliente con pedidos da 500 `SQLSTATE[23000] … FOREIGN KEY constraint failed`. La causa: `UserAdminService.php:142-148` y la FK `orders.userId` sin `onDelete` (`api/database/migrations/2026_05_18_000005_create_cart_order_tables.php:84`). `UserProvisioningTest::test_borrar_un_cliente_con_pedidos_no_revienta` **falla**.
- **Impacto:** incumple el art. 8 (conocer, actualizar, rectificar, suprimir y revocar) y los arts. 14-15 de la Ley 1581 (consultas en 10 días hábiles, reclamos en 15). Al no poder borrar, los datos se conservan sin finalidad.
- **Corrección:**
  - `GET /api/auth/me/export`: JSON con perfil, direcciones, pedidos, reseñas, consentimientos y conversaciones.
  - `POST /api/auth/me/delete-request`: pide la clave y registra la solicitud con su plazo.
  - `PrivacyService::anonymize(User)`: deja el usuario `DELETED`, anonimiza correo, nombre, cédula, teléfono y direcciones, conserva los pedidos por obligación contable (Estatuto Tributario, 5 años) con los datos del cliente seudonimizados, y revoca los tokens.
  - En `UserAdminService::delete()`, usar esa anonimización en lugar de `delete()`.
  - Un formulario de reclamos con radicado en la tienda.
- **Control:** Ley 1581 arts. 8, 14, 15 y 17 lit. j; Decreto 1377 arts. 9-11; ISO A.5.34 y A.8.10 (eliminación de información); ASVS V8.3.2.

#### M4. No hay bitácora de acciones sensibles
- **Quién:** cualquier empleado. Lo que hace no deja rastro.
- **Evidencia:** no existe tabla de auditoría ni de actividad (no hay migraciones `audit|activity`). Un cambio de rol y estado hecho por el SuperAdmin no queda registrado: `EmployeeWritesAuditTest::test_los_cambios_sensibles_quedan_en_una_bitacora_con_quien_y_cuando` **falla**. `refundPayment` (`PaymentService.php:259`) no guarda quién reembolsó; solo `verifyPayment` guarda `verifiedBy`.
- **Impacto:** no se puede investigar un fraude interno (A1, A2) ni demostrar ante la SIC quién accedió a datos personales o los cambió.
- **Corrección:** crear la tabla `audit_logs` (`actorId`, `action`, `subjectType`, `subjectId`, `before`, `after`, `ip`, `userAgent`, `createdAt`) y un `AuditService::record()`. Llamarlo desde `UserAdminService`, `RoleService::assign/update`, `PaymentService` (verify, refund, cancel, update), `OrderService::updateOrderStatus`, los ajustes de stock y de precios, `SettingsService` (pagos y legal) y `EmailChangeService`. Una pantalla de solo lectura para el SuperAdmin y retención de al menos 1 año.
- **Control:** OWASP A09; ASVS V7.1-7.2; ISO A.8.15, A.8.16; Ley 1581 art. 17 lit. d.

#### M5. Las imágenes subidas conservan los metadatos EXIF (incluida la ubicación GPS)
- **Quién:** cliente, porque sube su diseño o su foto.
- **Evidencia:** `api/app/Services/Settings/ImageUploadService.php:51` guarda los bytes tal cual. `UploadAbuseTest::test_las_imagenes_subidas_no_conservan_metadatos_exif` **falla**: el marcador GPS sigue en el archivo público. El mismo guardado acepta un políglota `GIF89a…<?php …?>` como `.gif`. No se ejecuta gracias a `api/public/.htaccess`, pero el código queda en disco.
- **Impacto:** se publica en `/uploads/...` la ubicación, el equipo y la fecha de la foto del cliente. Es una fuga de datos personales.
- **Corrección:** en `store()`, volver a codificar con GD (`imagecreatefromstring` y luego `imagejpeg`/`imagepng`/`imagewebp`) antes de guardar. Eso borra el EXIF y cualquier carga añadida. Se pueden conservar la orientación (aplicada) y el perfil de color.
- **Control:** OWASP A04; ASVS V12.1-12.2 y V8.3.x; ISO A.8.28, A.8.11 (enmascaramiento); Ley 1581 art. 4 lit. g.

#### M6. Dependencias con avisos que sí aplican a este uso
- **Evidencia (`composer audit`):**
  - `laravel/framework v12.59.0`: avisos de TrustProxies y X-Forwarded-*, "Sanctum guard can resolve the lowest-ID user…", `in`/`Rule::in` con comparación laxa, validación de email con DoS, y otros.
  - `symfony/http-foundation v7.4.8`: "Trusted Forwarded Headers … Let Clients Choose Their IP". Con `trustProxies('*')` agrava M1.
  - `guzzlehttp/guzzle 7.10.0`: confusión de host, relevante para `SafeRemoteFetch`.
  - `dompdf/dompdf v3.1.5`: lectura de archivos locales vía SVG. Solo aplica si un PDF incrusta HTML del usuario; hoy las vistas PDF reciben datos del panel.
  - `league/commonmark 2.8.2`: XSS y DoS. Solo aplica si se procesa Markdown del usuario (sin verificar).
- **Evidencia (`npm audit --omit=dev`, 9 avisos: 1 crítico, 7 altos, 1 moderado):**
  - `react-router(-dom) 7.9.6`: open redirect y XSS por `javascript:` y `//`; la mayoría de los avisos son de SSR y la tienda es SPA.
  - `dompurify 3.4.17`: aviso alto ≤ 3.4.18. Es el sanitizador de `LegalPage.tsx:108`.
  - `prosemirror-view 1.41.3` y `@tiptap/*`: XSS al pegar, en el editor del panel.
  - `markdown-it 14.1.0`, `linkify-it`, `fflate`.
  - `cross-spawn` (crítico): es de build, no llega al navegador.
- **Corrección:** `composer update laravel/framework symfony/* guzzlehttp/* dompdf/dompdf league/commonmark vlucas/phpdotenv --with-all-dependencies` (Laravel 12.x más reciente), y `npm audit fix` en `web/`: `react-router-dom` ≥ 7.18.8, `dompurify` ≥ 3.5.x, `prosemirror-view` ≥ 1.42.3. Volver a correr ambas suites.
- **Control:** OWASP A06; ASVS V14.2.1; ISO A.8.8.

#### M7. Producción no tiene aún los arreglos de hoy (cabeceras, `/health`) y el token vive en `localStorage` sin CSP
- **Evidencia (GET pasivos, 2026-12-23):**
  - `https://api.toclex.com/api/health` responde `"environment":"production"` (el arreglo de hoy no está desplegado).
  - Cabeceras de `https://api.toclex.com`: solo `Content-Security-Policy: upgrade-insecure-requests`, `X-Powered-By: PHP/8.3.38` y `Server: LiteSpeed`. Faltan `nosniff`, `X-Frame-Options`, HSTS y `Referrer-Policy`.
  - Cabeceras de `https://toclex.com`: tiene `nosniff` y `Referrer-Policy`, pero faltan `X-Frame-Options` (clickjacking), HSTS y `Permissions-Policy`, y sobra `X-Powered-By: PHP/8.3.38`. El `web/.htaccess` local ya las trae, sin commitear.
  - El token de sesión se guarda en `localStorage` (`web/src/services/auth.service.ts:28-40`). Dura 7 días (`api/config/sanctum.php:54`).
- **Impacto:** un XSS, por ejemplo a través de una dependencia de M6, roba el token. Sin CSP no hay segunda barrera.
- **Corrección:**
  - Desplegar los cambios de `api/` (`SecurityHeaders`, `/health`) y de `web/.htaccess`.
  - Añadir una CSP real en `web/.htaccess`: `default-src 'self'; script-src 'self' https://www.googletagmanager.com …; connect-src 'self' https://api.toclex.com …; frame-ancestors 'self'; object-src 'none'; base-uri 'self'`. Probarla primero con `Content-Security-Policy-Report-Only`.
  - Quitar `X-Powered-By` con `Header unset X-Powered-By` en `api/public/.htaccess` o con `expose_php=Off`.
  - A mediano plazo, sesión en cookie `HttpOnly; Secure; SameSite=Lax` (Sanctum SPA) o tokens cortos con renovación.
- **Control:** OWASP A05; ASVS V3.2.3, V14.4.x; ISO A.8.9 y A.8.26.

#### M8. La política de privacidad por defecto no cumple el contenido mínimo
- **Evidencia:** `web/src/context/SettingsContext.tsx:313-334` (el texto que se usa si el panel no tiene otro). No identifica al responsable (razón social, NIT, domicilio, correo y teléfono), no detalla finalidades por cada dato (cédula, teléfono, diseño, chat con IA), ni el tratamiento de datos de menores y sensibles. Tampoco tiene el procedimiento y los plazos de consultas y reclamos (10 y 15 días hábiles), el área responsable, la fecha de vigencia y su versión, la transferencia internacional (Groq/IA, Meta, Google Analytics, Wompi y Mercado Pago, que operan fuera de Colombia) ni el período de conservación. El contenido real en producción está **sin verificar**.
- **Corrección:** redactar la Política de Tratamiento según el art. 13 del Decreto 1377 y un Aviso de Privacidad (art. 15), y cargarlos en Configuración → Legal. Guardar `policyVersion` y `effectiveDate` en `legal_settings` para enlazarlos con A3. Revisar la obligación de inscribirse en el RNBD de la SIC según los activos.
- **Control:** Ley 1581 arts. 12, 13, 17 y 26; Decreto 1377 arts. 13-15; ISO A.5.34.

### BAJO

#### B1. Enumeración de cuentas
- `AuthController.php:34-36`: el registro responde 409 "El email ya está registrado". `UserProvisioningTest::test_el_registro_no_revela_si_el_correo_ya_tiene_cuenta` **falla** (409 frente a 201).
- `AuthController.php:73-75`: con la contraseña correcta, una cuenta desactivada responde "Tu cuenta está desactivada", lo que confirma que la clave es buena.
- `EmailChangeService.php:215-216`: "Ese correo ya está registrado en otra cuenta". Pide sesión y clave, así que el riesgo es menor.
- El login y el olvido de contraseña sí responden igual (pasa `test_login_no_distingue_usuario_inexistente_de_clave_mala`).
- **Corrección:** en el registro, responder siempre "Te enviamos un correo para activar tu cuenta" y avisar por correo al dueño si ya existía (requiere B4).
- **Control:** ASVS V2.2.x y V3; ISO A.8.5.

#### B2. Las reseñas públicas publican el nombre completo y el id interno del cliente
- `api/app/Services/Catalog/ReviewService.php:286-305` (`format`) sirve `/reviews/product/{id}` y `/reviews/{id}` con `userId` y `user.name` completos. En cambio `/reviews/featured` ya usa `publicName()` ("Nombre I."). `PersonalDataPrivacyTest::test_las_resenas_publicas_no_publican_nombre_completo_ni_id_del_cliente` **falla**.
- **Corrección:** en `format()`, para lectores que no sean el autor ni staff, devolver `user.name = publicName(...)` y quitar `userId` y `user.id`. Para "mi reseña" usar `isMine: bool`.
- **Control:** Ley 1581 art. 4 lit. f (circulación restringida); ISO A.5.34, A.8.11; ASVS V8.3.4.

#### B3. Logs sin rotación ni retención definida
- `api/.env` y `.env.example`: `LOG_STACK=single`, `LOG_LEVEL=debug`. El log local pesa 352 MB y nunca rota. En producción está sin verificar.
- Lo positivo: la prueba `test_los_logs_no_guardan_claves_ni_tokens` **pasa**, porque los flujos de auth no escriben claves ni tokens, y los webhooks pasan por `SecretRedactor`.
- **Corrección:** en producción, `LOG_STACK=daily`, `LOG_DAILY_DAYS=30` y `LOG_LEVEL=warning`. Documentar la retención en la política.
- **Control:** ISO A.8.15 y A.8.10; ASVS V7.1.

#### B4. Registro sin verificación de correo, sin MFA para el SuperAdmin y sin chequeo de contraseñas filtradas
- `AuthController.php:42-51` activa la cuenta y entrega el token sin verificar el correo. Cualquiera puede registrar el correo de otra persona y bloquearle el registro, o ensuciar los datos de un tercero.
- No hay segundo factor para el rol 1.
- La regla de la contraseña es solo `min:8`.
- **Corrección:** verificación de correo antes de comprar (o `status=PENDING`), `Password::min(8)->uncompromised()`, y TOTP obligatorio para el SuperAdmin.
- **Control:** ASVS V2.1.7, V2.8, V2.5; ISO A.5.17 y A.8.5.

#### B5. La caché de `web/seo.php` crece con cualquier query
- `web/seo.php:83-99`: cada combinación de parámetros (fuera de `utm_*` y similares) crea un archivo de caché nuevo en disco. Un bot puede llenar el disco del hosting. No se verificó de forma dinámica, para no hacer carga en producción.
- **Corrección:** cachear solo los parámetros conocidos (`page`, `q`, `category`, …) y descartar los demás, o poner un tope de archivos y limpiarlos por antigüedad.
- **Control:** ISO A.8.6 (capacidad); ASVS V11.1.

#### B6. Contraseñas de la base local en texto plano en `docker-compose.yml`
- `docker-compose.yml:8` y `:11`: `MYSQL_ROOT_PASSWORD` y `MYSQL_PASSWORD` están escritas en el archivo; es el pendiente H-2 de la auditoría anterior. Solo afecta al entorno local, pero el puerto 3307 queda expuesto en el equipo.
- **Corrección:** `${DB_ROOT_PASSWORD}` y `${DB_PASSWORD}` desde un `.env` local ignorado por git, y publicar el puerto solo en `127.0.0.1:3307`.
- **Control:** ISO A.8.24 y A.8.9.

## 3. Lo que se verificó y está bien (no volver a revisar)

- **Registro:** ignora `roleId`, `role`, `permissions`, `isAdmin`, `status`, `id` y `resetToken`, y siempre crea un Cliente ACTIVO sin permisos.
- **Correos duplicados:** se rechazan aunque vengan en mayúsculas o con espacios, porque todos los caminos normalizan con `strtolower(trim())`.
- **Login:** mismo mensaje para un usuario inexistente que para una clave mala. Las cuentas INACTIVE o SUSPENDED no entran, ni una cuenta con `passwordHash` vacío.
- **Panel `/users` con `users.view`:** no crea staff (roles 1, 3 y 4), no convierte clientes en staff, no ve, edita ni borra cuentas de staff (incluida la propia) y responde 404. El Cajero recibe 403 en `/users`.
- **Revocación:** desactivar a un cliente corta sus tokens al instante (`Sanctum::authenticateAccessTokensUsing`). Bajarle el rol a un empleado le quita el panel en la siguiente petición, porque los permisos se leen del rol en cada request.
- **Cambio de correo propio:** pide la clave actual, no permite tomar el correo de otra cuenta, se confirma desde el correo nuevo con un token de un solo uso, avisa al correo anterior y cierra todas las sesiones.
- **Recuperación de contraseña:** el token se guarda con SHA-256, vence en 1 hora, no se escribe en el log y el reset cierra todas las sesiones. Cambiar la clave cierra las demás sesiones.
- **`user:superadmin`:** exige al menos 8 caracteres. POS y Fábrica guardan sus clientes en tablas aparte (`POSCustomer`, `MfgClient`) que no inician sesión. La venta por chat no crea usuarios.
- **Chat web:** el token de una conversación no deja leer otra; un token inventado da 401.
- **Rutas públicas sin datos personales:** `settings/public`, `products`, `reviews/featured`, `seo/*`, `sitemap`, `feed`, `llms.txt`, `pagar/{n}` sin firma, `announcements` y `health` no exponen correo, cédula ni teléfono.
- **Perfil y panel:** no devuelven `passwordHash`, el hash `$2y$` ni `resetToken`.
- **Subidas:** se valida el contenido con `getimagesizefromstring`, la extensión la pone el servidor, el nombre es aleatorio o pasa por slug (sin `../`), la carpeta está en lista blanca, el tope es de 10 MB y un visitante recibe 401. Se rechazan PHP renombrado, SVG con script y HTML con MIME falso. `api/public/.htaccess` bloquea la ejecución en `uploads/`, `imgcache/` y `storage/`. El borrado de imágenes es solo de admin y no escapa de `uploads/`.
- **XSS:** el front tiene un único `dangerouslySetInnerHTML` (`LegalPage.tsx:108`) y pasa por DOMPurify. El JSON-LD escapa `<` (`web/src/lib/seoHead.ts:43`) y `web/seo.php` usa `htmlspecialchars` y `JSON_HEX_TAG`. Las vistas de correo usan `{{ }}` (`nl2br(e())` en el handoff).
- **SQL:** los `whereRaw`/`selectRaw` van con bindings, los `orderBy` dinámicos tienen lista blanca (productos, pedidos, pagos, usuarios) y `InjectionFuzzTest` pasa.
- **SSRF:** `uploads/from-url` es solo de admin y pasa por `SafeRemoteFetch`. `seo.php` usa `CURLOPT_FOLLOWLOCATION=false` hacia un `apiBase` fijo.
- **CORS:** lista blanca por `.env` y `supports_credentials=false`. En producción, un origen ajeno no recibe `Access-Control-Allow-Origin`.
- **Producción, archivos sensibles:** `/.env`, `/.git/HEAD`, `composer.json`, `package.json`, `/storage/logs/laravel.log`, `/uploads/` y `/dist/` responden 403 o 404. `/api/doc` y `/api/doc.json` dan 403. Los `.map` dan 403 y el bundle no trae `sourceMappingURL`.
- **Secretos en git:** no aparecen llaves reales en el historial de los tres repos (solo ejemplos de prueba y `prv_test_…xxxx` en `.env.example`) y no hay `.env` versionado.
- **Pruebas previas de hoy:** IDOR entre clientes, pagos y webhooks (firma y monto), idempotencia de estados, caja ajena y las demás siguen pasando.

## 4. Pruebas nuevas

Se corren desde `api/`:

```
php -d extension=pdo_sqlite -d extension=sqlite3 -d memory_limit=2G vendor/bin/phpunit --filter "UserProvisioningTest|PersonalDataPrivacyTest|UploadAbuseTest|EmployeeWritesAuditTest"
```

| Archivo | Prueba | Estado | Hallazgo |
|---|---|---|---|
| UserProvisioningTest | test_el_registro_ignora_campos_de_rol_estado_y_permisos | pasa | — |
| UserProvisioningTest | test_no_se_registra_un_correo_existente_con_mayusculas_o_espacios | pasa | — |
| UserProvisioningTest | test_el_registro_no_revela_si_el_correo_ya_tiene_cuenta | **falla** | B1 |
| UserProvisioningTest | test_login_no_distingue_usuario_inexistente_de_clave_mala | pasa | — |
| UserProvisioningTest | test_un_usuario_desactivado_o_suspendido_no_inicia_sesion | pasa | — |
| UserProvisioningTest | test_un_usuario_sin_contrasena_no_puede_entrar | pasa | — |
| UserProvisioningTest | test_el_limite_de_registro_no_se_salta_cambiando_x_forwarded_for | **falla** | M1 |
| UserProvisioningTest | test_con_users_view_no_se_crea_staff_ni_con_campos_de_mas | pasa | — |
| UserProvisioningTest | test_con_users_view_no_se_toca_ninguna_cuenta_de_staff_ni_la_propia | pasa | — |
| UserProvisioningTest | test_con_users_view_no_se_convierte_un_cliente_en_staff | pasa | — |
| UserProvisioningTest | test_el_cajero_no_entra_a_usuarios | pasa | — |
| UserProvisioningTest | test_un_empleado_no_puede_tomar_la_cuenta_de_un_cliente_cambiandole_el_correo | **falla** | A1 |
| UserProvisioningTest | test_desactivar_a_un_cliente_corta_sus_tokens_al_instante | pasa | — |
| UserProvisioningTest | test_bajarle_el_rol_a_un_empleado_le_quita_el_panel_con_el_mismo_token | pasa | — |
| UserProvisioningTest | test_borrar_un_cliente_con_pedidos_no_revienta | **falla** | M3 |
| UserProvisioningTest | test_el_cambio_de_correo_exige_la_clave_y_no_pisa_otra_cuenta | pasa | — |
| UserProvisioningTest | test_confirmar_el_cambio_de_correo_cierra_las_sesiones_y_el_token_es_de_un_solo_uso | pasa | — |
| UserProvisioningTest | test_un_visitante_no_se_hace_pasar_por_un_cliente_en_el_chat_web | **falla** | M2 |
| UserProvisioningTest | test_el_token_del_chat_web_no_abre_otra_conversacion | pasa | — |
| UserProvisioningTest | test_el_superadmin_por_comando_no_queda_con_clave_debil | pasa | — |
| PersonalDataPrivacyTest | test_el_registro_exige_la_autorizacion_de_tratamiento_de_datos | **falla** | A3 |
| PersonalDataPrivacyTest | test_existe_donde_guardar_la_prueba_de_la_autorizacion | **falla** | A3 |
| PersonalDataPrivacyTest | test_el_titular_puede_descargar_sus_datos_y_pedir_la_supresion | **falla** | M3 |
| PersonalDataPrivacyTest | test_las_resenas_publicas_no_publican_nombre_completo_ni_id_del_cliente | **falla** | B2 |
| PersonalDataPrivacyTest | test_las_rutas_publicas_no_filtran_correo_cedula_ni_telefono | pasa | — |
| PersonalDataPrivacyTest | test_el_perfil_y_el_panel_no_devuelven_hash_ni_token_de_recuperacion | pasa | — |
| PersonalDataPrivacyTest | test_los_logs_no_guardan_claves_ni_tokens | pasa | — |
| PersonalDataPrivacyTest | test_el_token_de_recuperacion_se_guarda_hasheado_y_vence | pasa | — |
| UploadAbuseTest | test_el_visitante_no_sube_nada | pasa | — |
| UploadAbuseTest | test_php_renombrado_svg_con_script_y_mime_falso_se_rechazan | pasa | — |
| UploadAbuseTest | test_poliglota_gif_php_queda_como_gif_con_nombre_del_servidor | pasa | (M5, mitigado) |
| UploadAbuseTest | test_imagen_mayor_a_10_mb_se_rechaza | pasa | — |
| UploadAbuseTest | test_las_imagenes_subidas_no_conservan_metadatos_exif | **falla** | M5 |
| EmployeeWritesAuditTest | test_con_permiso_de_lectura_de_pagos_no_se_reembolsa | **falla** | A2 |
| EmployeeWritesAuditTest | test_con_permiso_de_lectura_de_productos_no_se_reasignan_codigos_de_barras | **falla** | A2 |
| EmployeeWritesAuditTest | test_los_cambios_sensibles_quedan_en_una_bitacora_con_quien_y_cuando | **falla** | M4 |

**Suite completa (2026-12-23):** 652 pruebas, 6.725 aserciones, 14 fallas y 2 omitidas.
- 13 de las fallas son las pruebas nuevas de la tabla: cada una demuestra su hallazgo y pasará cuando se corrija.
- La 14.ª, `Flows\Messaging\StoreAssistantTest::test_personalizables_con_colores_tallas_zonas_y_precio_de_referencia`, no es de seguridad. Pasa sola y coincide con cambios en curso en `StoreAssistantTools.php` (en el árbol de trabajo hay otro trabajo en paralelo).

## 5. Pendientes de la auditoría anterior (`SECURITY_AUDIT.md`, 2025-12-27, backend Node)

| Id anterior | Tema | Estado hoy |
|---|---|---|
| C-1 | React2Shell CVE-2025-55182 | Corregido (React 19.2.x; la tienda es SPA sin RSC) |
| H-1 | `jws` en backend Node | No aplica (el backend Node se reemplazó por Laravel) |
| H-2 | Credenciales en docker-compose | **Abierto** (B6; solo afecta a las claves de MariaDB local; la llave de Groq ya va por variable) |
| M-1 | Sin rate limiting en auth | Corregido (throttle `login`, `auth-sensitive`), pero se salta por M1 |
| M-2 | Validación de entrada | Corregido (`$request->validate` en todos los controladores revisados; `InjectionFuzzTest` pasa) |
| M-3 | Token en localStorage | **Abierto** (M7) |
| M-4 | Cabeceras HTTP | Corregido en el código, **pendiente de desplegar** (M7) |
| M-5 | CORS permisivo | Corregido (lista blanca y sin credenciales) |
| L-1 | Datos sensibles en logs | Corregido para auth y webhooks (`SecretRedactor`); retención abierta (B3) |
| L-2 | Errores detallados | Corregido en el código (sin traza con `APP_DEBUG=false`); `APP_DEBUG` de producción sin verificar |
| L-3 | Timeouts en requests | Corregido en `SafeRemoteFetch` y `seo.php` |
| L-4 | Versiones sin fijar | Abierto, como avisos de dependencias (M6) |
| L-5 | Sin CSP | **Abierto** (M7) |
| L-6 | HTTPS en desarrollo | No aplica a producción (HTTPS activo; falta HSTS, M7) |
| Hoy | 194 escrituras con `*.view` | **Abierto** (A2) |

## Orden sugerido de corrección

1. A1 (correo por empleado) y M2 (chat web): son cambios chicos, en un solo servicio cada uno.
2. Desplegar lo ya corregido (M7) y fijar `trustProxies` (M1).
3. A2: permisos de escritura y migración de roles.
4. Ley 1581: A3 (consentimiento y su prueba), M8 (política), M3 (derechos y anonimización) y M4 (bitácora).
5. M5 (volver a codificar las imágenes), M6 (actualizar dependencias) y los Bajos.
