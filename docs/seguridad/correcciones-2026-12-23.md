# Correcciones de seguridad y datos personales, 23 de diciembre de 2026

Acompaña a `auditoria-2026-12-23.md`. Aquí está qué se corrigió de cada hallazgo, qué quedó pendiente y con qué prueba se comprueba. Las pruebas están en `api/tests/Feature/Security/`.

## Hallazgos de la auditoría

| Id | Hallazgo | Estado | Corrección | Prueba |
|---|---|---|---|---|
| A1 | Un empleado se quedaba con la cuenta de un cliente cambiándole el correo | Corregido | `UserAdminService::update`: solo el SuperAdmin cambia el correo de otra persona; el titular lo cambia desde su perfil, con confirmación. Si cambia el correo, el rol o el estado, se cierran las sesiones. Todo queda en la bitácora | `UserProvisioningTest`, `PrivacyRightsTest` |
| A2 | Hay escrituras protegidas con permisos de lectura (`*.view`) | Corregido | Hay 26 permisos de editar (`<modulo>.manage`). En POST, PUT, PATCH y DELETE, `CheckPermission` exige el de editar en lugar del de ver (`App\Support\WritePermissions`); así quedan cubiertas las 185 escrituras y las rutas nuevas. Cinco POST que solo generan algo (imágenes y etiquetas de códigos, validar, generar código) siguen con ver. El Administrador (dueño de la licencia) edita todo lo que ya veía, pagos incluidos; el Cajero solo ve; los roles personalizados conservan lo que podían hacer. En el editor de roles, al marcar editar se marca ver | `WritePermissionsTest`, `EmployeeWritesAuditTest` |
| A3 | El registro no pedía la autorización de tratamiento de datos | Corregido | `acceptPrivacy` es obligatorio. La tabla `data_consents` guarda la finalidad, la versión de la política, el canal, la fecha, la IP y el navegador. La casilla del registro empieza sin marcar | `PersonalDataPrivacyTest`, `PrivacyRightsTest` |
| M1 | El límite del registro se saltaba cambiando `X-Forwarded-For` | Corregido | El limitador `register` también cuenta por la conexión real (`REMOTE_ADDR`) y por hora. El olvido de contraseña tiene un tope por correo. Los proxies de confianza se pueden fijar con `TRUSTED_PROXIES` | `UserProvisioningTest` |
| M2 | Un visitante del chat web se hacía pasar por un cliente | Corregido | Sin sesión solo se reutiliza un contacto anónimo; el contacto de una cuenta no se modifica | `UserProvisioningTest` |
| M3 | El titular no podía descargar ni suprimir sus datos; borrar un cliente con pedidos daba error 500 | Corregido | `GET /api/auth/me/export` y `POST /api/auth/me/delete-request`, que pide la contraseña. Con pedidos la cuenta se anonimiza y los pedidos se conservan por la ley contable; el panel hace lo mismo. Las solicitudes quedan en `privacy_requests` | `PrivacyRightsTest`, `UserProvisioningTest` |
| M4 | No había bitácora | Corregido | Tabla `audit_logs` y `AuditService`: usuarios, roles, pagos (verificar, reembolsar, cancelar, editar), estados de pedido, configuración y privacidad. Las claves y los tokens se guardan ocultos | `EmployeeWritesAuditTest`, `PrivacyRightsTest` |
| M5 | Las fotos subidas conservaban el EXIF con la ubicación GPS | Corregido | `ImageMetadataStripper` quita EXIF, XMP, IPTC y comentarios, y lo que venga pegado después de la imagen, sin recomprimirla. Conserva el perfil de color. Las fotos giradas por EXIF se enderezan | `UploadAbuseTest`, `ImageMetadataStripperTest` |
| M6 | Había dependencias con fallas conocidas | Corregido | Se actualizaron sin cambiar de versión mayor: Laravel 12.78, Symfony 7.4.27, Guzzle 7.19, dompdf 3.1.6, CommonMark 2.11 y Pint 1.33. En la web se corrió `npm audit fix` | `composer audit` y `npm audit --omit=dev` dan 0 avisos |
| M7 | A producción le faltaban las cabeceras de seguridad y `/health` mostraba el entorno | Corregido en código; falta desplegar | `SecurityHeaders`, `/health` sin el entorno y `web/.htaccess` (de la primera ronda) | `RouteSweepTest` y revisión con `curl -I` después del despliegue |
| M8 | La política de privacidad estaba incompleta | Parcial | El texto base ahora trae responsable, finalidades, transferencias, derechos, plazos, seguridad y vigencia. En el chat web hay un aviso de privacidad | Falta revisar el texto publicado en Administración → Legal y completar la razón social y el NIT |
| B1 | El registro dice si un correo ya tiene cuenta | Riesgo aceptado | Para igualar la respuesta hay que verificar el correo antes de entrar (B4). Mientras tanto, el registro tiene límite por IP y por conexión | `UserProvisioningTest` (queda como incompleto, con el motivo) |
| B2 | Las reseñas públicas mostraban el nombre completo y el id del cliente | Corregido | La tienda muestra "Nombre A." y no muestra el id; el autor sigue viendo su reseña completa | `PersonalDataPrivacyTest` |
| B3 | Los logs quedaban en modo debug en un solo archivo | Corregido en `.env.example` | `LOG_STACK=daily`, `LOG_DAILY_DAYS=30`, `LOG_LEVEL=warning`. Falta ponerlo en el `.env` de Hostinger | No aplica |
| B4 | No se verifica el correo y no hay doble factor | Pendiente | Mejora propuesta: verificación del correo, contraseñas filtradas (`uncompromised`) y TOTP para el SuperAdmin | No aplica |
| B5 | La caché de `seo.php` se podía llenar con parámetros inventados | Corregido | Lista blanca de parámetros, valores de 100 caracteres como máximo y limpieza de las copias de más de un día | No aplica |
| B6 | Las claves de MariaDB estaban escritas en `docker-compose.yml` | Corregido | Se leen del `.env` y el puerto queda solo en `127.0.0.1` | No aplica |

## Pruebas

Suite de la API, desde `api/`:

```
php -d extension=pdo_sqlite -d extension=sqlite3 -d memory_limit=2G vendor/bin/phpunit
```

Pruebas nuevas de esta ronda: `PrivacyRightsTest` (12) y `ImageMetadataStripperTest` (3). También `WritePermissionsTest` (8). Queda una marcada como incompleta a propósito: B1, que es un riesgo aceptado.

## Segunda ronda: el dueño administra su equipo

El SuperAdmin es el desarrollador; el Administrador es el dueño de la licencia.

| Cambio | Detalle | Prueba |
|---|---|---|
| El Administrador tiene todos los permisos del negocio | Migración `2026_12_23_000005` y seeder: todos los de `RoleService::AVAILABLE_PERMISSIONS`. Lo técnico sigue siendo del SuperAdmin | `PermissionsByRoleTest` |
| El dueño crea su equipo y sus roles sin poder escalar | Las rutas de roles piden `roles.view` y `roles.manage` en lugar de `admin`. Nadie que no sea SuperAdmin puede dar un permiso que no tiene, editar su propio rol, tocar el rol SuperAdmin, asignárselo a alguien ni cambiarse el rol a sí mismo. `UserPolicy` aplica las mismas reglas a las cuentas del equipo | `PermissionsByRoleTest`, `UserProvisioningTest` |

## Errores de la revisión que afectaban a los clientes

| Error | Corrección | Prueba |
|---|---|---|
| Un invitado llenaba el pago completo y fallaba al final (crear el pedido exige sesión) | El checkout pide iniciar sesión o crear cuenta antes del formulario y lo completa con los datos de la cuenta | `tsc`, vitest |
| Mercado Pago vaciaba el carrito antes de pagar; si el cliente cancelaba, lo perdía | El carrito se vacía en la confirmación, cuando el pago queda aprobado o pendiente | vitest |
| Después de pagar no se llegaba a la página del pedido | Wompi, pago manual y la URL de regreso de Mercado Pago van a `/pedido/{número}`. El descriptor de la tarjeta usa la marca de la tienda | Suite de la API |
| El arqueo de caja sumaba las ventas con tarjeta y transferencia al efectivo esperado | `my-session` devuelve `cashSales` y `expectedCash` con la misma regla del cierre | `CashSessionFlowTest` |
| La lista de pedidos solo traía los 20 más recientes | Se cargan hasta 500, en bloques de 100; si hay más, la pantalla lo avisa | vitest |

Resultado: 679 pruebas de la API (2 omitidas y 1 incompleta, B1) y 423 de la web, sin fallas. `tsc` sin errores.
