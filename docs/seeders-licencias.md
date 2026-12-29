# Seeders por licencia

Cómo nace una licencia (tienda) desde cero y cómo se carga TOCLEX encima. Revisado el 28 de diciembre de 2026.

## Comandos

Licencia nueva, base vacía (producción):

```
php artisan migrate --force
php artisan db:seed --force
php artisan user:superadmin <correo>
```

En producción `db:seed` carga solo la base común (`ProductionSeeder`). Fuera de producción (local) además carga TOCLEX completa y los usuarios demo (`DemoUserSeeder`).

Licencia TOCLEX, en producción o en local, después de la base:

```
php artisan db:seed --class=ToclexSeeder --force
```

Se puede correr las veces que haga falta. Cada `Toclex*Seeder` se puede correr también solo, con `php artisan db:seed --class=<Nombre> --force`.

Solo la base, en cualquier entorno: `php artisan db:seed --class=ProductionSeeder --force`.

Licencias que ya existen, cuando un despliegue trae cambios de datos pendientes (como `lastChanges.sql` en los proyectos PHP):

```
php artisan db:seed --class=LastChangesSeeder --force
```

## Qué es base y qué es licencia

- **Base (`ProductionSeeder`, `data/*.php`)**: lo que necesita cualquier tienda para que cada app abra y se use, sin nombre, colores ni textos de ninguna marca. Corre siempre sin pisar lo editado.
- **Licencia nueva (`data/license.php`, `data/legal.php`)**: parte de la base que solo entra la primera vez, cuando la base no tiene la marca de carga (`productionInitialDataLoaded`) ni productos. Cada ajuste se crea solo si falta y cada registro solo si su tabla está vacía. Una tienda que ya existe no recibe nada de aquí.
- **Pendiente para todas (`LastChangesSeeder`)**: los cambios de datos que deben llegar a las licencias que ya existen. Cada paso se puede correr dos veces, no borra ni pisa lo editado y no trae datos de ninguna marca. También va en la base, para que una licencia nueva nazca igual. Solo lleva lo pendiente: cuando ya corrió en todas las licencias, el paso se quita (queda en git y en la base). `db:seed` lo corre después de la base, sin efecto en una base nueva. Los cambios de estructura son migraciones, no van aquí.
- **Seeders de una licencia**: llevan su nombre (`Toclex<Algo>Seeder`, datos en `data/toclex/`) y se llaman desde `ToclexSeeder`.
- **Licencia TOCLEX (`ToclexSeeder`, `data/toclex/`)**: la marca, envíos, asistente, proveedores, modelos de fotos, empaque, colecciones, campañas y, cuando se defina, la portada.

## Auditoría por app

Columnas: lo que la app necesita para usarse sin errores, quién lo siembra y cómo estaba antes de este ajuste.

### Tienda (web pública)

| Necesita | Lo siembra | Antes |
|---|---|---|
| Nombre, descripción y redes de la tienda (`general_settings`) | Licencia nueva: «Mi tienda», redes vacías | Faltaba: la web mostraba su valor de reserva, que es TOCLEX |
| Apariencia (`appearance_settings`) | Licencia nueva: colores neutros | Faltaba: la web caía a los colores de TOCLEX |
| Métodos de pago (`payment_settings`) | Licencia nueva: los 6 tipos, todos apagados y sin llaves | Faltaba: la web mostraba Wompi prendido con una llave de simulación |
| Textos legales (`legal_settings`) | Licencia nueva: términos, privacidad (Ley 1581) y cambios, hablan de «la tienda» | Faltaba: la web mostraba textos que nombran a TOCLEX |
| Portada del constructor (`store_pages` home) | Base: la portada de la plataforma, publicada | Ya estaba |
| Catálogo: categorías, tallas, colores, tipos, zonas | Base | Ya estaba |
| Guía de tallas de cada tipo | Base: al crear el tipo | Faltaba: la migración de guías corre antes de que existan los tipos y no los enlazaba |
| Plantillas 3D del personalizador y patronajes | Base | Ya estaba |
| Envíos (zonas, transportadoras) | Nadie en la base: cada tienda configura los suyos | Igual. TOCLEX los trae |

### Administración (panel)

| Necesita | Lo siembra | Antes |
|---|---|---|
| Roles: SuperAdmin, Cliente, Administrador (dueño), Cajero | Base, solo si no hay roles | Ya estaba |
| Permisos del dueño completos, incluido `pages.manage` | Base: `RoleService::AVAILABLE_PERMISSIONS` | Ya estaba |
| Lista de permisos del SuperAdmin | Base: la misma lista actual | Tenía nombres viejos (`products.create`…). No cambiaba nada: el SuperAdmin entra a todo por `roleId 1` |
| Nombre de la tienda en recibos y correos (`store_settings`) | Licencia nueva: «Mi tienda» | Faltaba |
| Consecutivos (pedidos, ventas, compras, Fábrica) | Nadie: `NumberSequenceService` crea cada serie al primer uso | Ya funcionaba |
| Usuarios | `php artisan user:superadmin <correo>`; el dueño se crea desde el panel | Igual |

### POS (caja)

| Necesita | Lo siembra | Antes |
|---|---|---|
| Una caja para abrir turno | Licencia nueva: «Caja principal» (`CAJA-1`), si no hay ninguna | Faltaba: no se podía abrir turno hasta crear una |
| Conceptos de retiros e ingresos | La migración `create_cash_movements` | Ya estaba |
| Ticket de impresión y etiqueta de código de barras | Base | Ya estaba |
| Rol Cajero con `pos.*` | Base | Ya estaba |

### Social Media (mensajería, publicaciones, campañas, IA)

| Necesita | Lo siembra | Antes |
|---|---|---|
| Kit de marca (`brand_kit`) | Licencia nueva: neutro («Mi tienda», sin hashtags) | Faltaba: el código caía al kit de TOCLEX |
| Categorías del conocimiento del asistente (cada entrada exige una) | Licencia nueva: 10 genéricas, con las mismas claves que TOCLEX | Faltaba: no se podía entrenar al asistente sin crear antes una categoría |
| Reglas del asistente | El prompt del sistema (`GroqAiAssistant`) ya las trae | Igual |
| Canales (WhatsApp, Instagram, Messenger) e IA | Nadie: son secretos, van en el panel | Igual |

### Fábrica (manufactura)

| Necesita | Lo siembra | Antes |
|---|---|---|
| Bodega del producto terminado | Licencia nueva: «Bodega principal», si no hay ninguna | Faltaba: el ajuste de producto terminado exige una bodega |
| Tallas propias de Fábrica | Licencia nueva: XS a XXL, si no hay ninguna | Faltaba |
| Procesos, talleres, tipos de prenda, insumos, clientes | Nadie: cada planta tiene los suyos | Igual |

## Lo que era de TOCLEX y lo genérico que estaba en TOCLEX

- En la base no quedaba nada de TOCLEX en los datos que siembra (la prueba `LicenciaNuevaSeederTest` lo revisa tabla por tabla). Se cambió «Zona frontal de la prenda» por «Zona del frente del producto» porque las zonas también sirven para tazas y cuadros.
- Lo que era de TOCLEX en el **código** pasó a sus datos (28 de diciembre de 2026, ver «Marca de TOCLEX fuera del código»). El código trae valores genéricos («Mi tienda», sin eslogan, sin logos, colores neutros).
- De TOCLEX a la base pasaron las categorías del asistente (eran genéricas salvo «Quiénes somos», que sigue en TOCLEX con la clave `toclex`).

## Qué pone al día cada seeder de TOCLEX

Todos se pueden correr otra vez sin duplicar. «Pisa» = lo deja como está en el repo aunque se haya cambiado en el panel (a propósito, porque lo del repo es lo aprobado).

| Seeder | Qué hace | ¿Pisa lo del panel? |
|---|---|---|
| `ToclexSeeder` marca | Nombre, eslogan, logos y colores (`data/toclex/identity.php`, los aplica `BrandIdentityService`) | Sí, a propósito |
| `ToclexMarcaSeeder` | Redes y demás datos de `general_settings` (`brand.php`), kit de marca, sus imágenes de reserva (`brand_kit.fallbacks`) y los textos de la portada (`home-texts.php`) | Redes: solo si están vacías. Kit: solo si falta o sigue neutro; las imágenes de reserva, siempre. Textos: solo los que faltan o siguen con el valor por defecto de la plataforma |
| `ToclexSeeder` envíos | Zonas y transportadoras | No: solo si faltan |
| `ToclexSeeder` asistente | Categorías y entradas por título | Sí, las entradas de TOCLEX; lo agregado a mano no se toca |
| `ToclexSeeder` productos y vitrina | `products.php` (vacío) y `model_videos` | Sí |
| `ToclexProveedoresSeeder` | 4 proveedores | No: si ya existe por nombre o teléfono, lo salta |
| `ToclexModelosSeeder` | La pareja de cada colección, bloqueada | Sí (son fijos de la marca) |
| `ToclexEmpaqueSeeder` | Empaque, etiquetas y materiales | No: solo agrega versiones y piezas nuevas |
| `ToclexFotosColeccionSeeder` | Fotos con modelo, lámina, prenda y pareja | Sí, esas casillas |
| `ToclexTonalidadesSeeder` | Par para prenda blanca de cada tinta | Sí, solo el par claro |
| `ToclexMockupsSeeder` | Mockups negra y blanca | Sí |
| `ToclexVersionesColoresSeeder` | «Versión clara» y colores de prenda | Sí: reemplaza los colores de prenda de cada diseño |
| `ToclexProductosSeeder` | Un producto por diseño | Crea los que faltan; en los que existen pone al día nombre, descripción y fotos por color |
| `ToclexCategoriasSeeder` | Categorías activas según las colecciones | Solo: apaga las que no tienen productos de colección. Desde `ToclexSeeder`: prende las de las colecciones y apaga las demás solo la primera vez |
| `ToclexImagenPrincipalSeeder` | Imagen principal 16:9 y 4:5 | Solo: sí. Desde `ToclexSeeder`: respeta la que el dueño subió con el botón |
| `ToclexCampanaSeeder` | Plan de campaña de cada colección | Conserva el estado de cada pieza |
| `ToclexCampanaRecursosSeeder` | Archivos de las piezas de campaña | Sí, los archivos; las publicadas siguen publicadas |
| `ToclexCampanasMarcaSeeder` | Campañas de marca de Social | Sí, las piezas; las publicadas siguen publicadas |
| `ToclexSeeder` portada | `data/toclex/home-page.php` | Hoy devuelve `null`: no toca nada. Con un documento, solo si la portada sigue en su versión 1 |

Orden dentro de `ToclexSeeder`: marca, envíos, asistente, productos, vitrina → proveedores, modelos, empaque → colecciones (fotos, tonalidades, mockups, versiones y colores, productos, categorías, imagen principal, plan de campaña, piezas de campaña) → campañas de marca → portada. Las colecciones solo corren si CONSTRUCTED SPIRITS o NO GRAVITY ya están montadas en el panel: su arte no viaja en el repo de la API.

## Marca de TOCLEX fuera del código

Qué vive ahora en datos y dónde:

| Qué | Dónde | Lo pone |
|---|---|---|
| Nombre, descripción, eslogan «Hazlo tuyo», logos y colores del sitio | `data/toclex/identity.php` | `ToclexSeeder` (siempre) y `brand:sync-identity --apply` |
| Redes, kit de marca (voz, hashtags `toclex`, colores) | `data/toclex/brand.php` | `ToclexMarcaSeeder` (solo si falta) |
| Logos `/brand/toclex-*` y kit de redes `/brand/redes/*-toclex*` a los que se vuelve | `brand.php` → `brand_kit.fallbacks` | `ToclexMarcaSeeder` (siempre) |
| Titular de «Personaliza tu prenda»: «Tu idea, en tu prenda. / Hazlo tuyo.» | `data/toclex/home-texts.php` → la parte `studio` de la portada | `ToclexMarcaSeeder` (solo lo que falta o sigue igual al de la plataforma) |

La parte `studio` ahora tiene textos editables en Marketing → Páginas (titular, frase resaltada y texto). La frase resaltada vacía usa el eslogan de Ajustes → General. El beneficio «Hazlo tuyo» de la parte `benefits` pasó a «Personalízalo» (solo afecta a las que se agreguen desde ahora).

En una tienda TOCLEX que ya existe (producción), una vez después del despliegue:

```
php artisan db:seed --class=ToclexMarcaSeeder --force
```

Solo completa: no cambia nombre, logos ni colores del sitio y no pisa lo editado. Sin correrlo, la franja de la portada muestra «Tu diseño, a tu manera.» con el eslogan resaltado, el kit de redes de Social → Marca queda vacío y un logo subido que se pierda vuelve al del sitio en vez de al de TOCLEX.

## Lo que cuestioné

1. **Siete comandos sueltos para una licencia.** Cada `Toclex*Seeder` se corría a mano y en orden, y el dueño tenía que acordarse de cuáles. Ahora `ToclexSeeder` los llama a todos en el orden de `paso-a-paso-coleccion.md`. Ninguno sobra ni duplica a otro; los dejo como archivos aparte porque cada uno sirve para poner al día una sola parte.
2. **`ToclexCategoriasSeeder` apagaba categorías en cada corrida.** Dentro del comando único habría apagado cada vez una categoría que el dueño prendió a mano. Desde `ToclexSeeder` ahora solo apaga la primera vez; solo sigue como antes.
3. **`ToclexImagenPrincipalSeeder` pisaba la imagen que el dueño sube con el botón.** Desde `ToclexSeeder` ahora la respeta.
4. **Crear ajustes «si faltan» en una tienda que ya existe es peligroso.** TOCLEX en local no tiene `payment_settings` y cobra con las llaves del entorno. Si la base creara los pagos apagados en una tienda existente, se le caería el pago. Por eso lo de licencia nueva solo entra sin la marca de carga y sin productos.
5. **La marca de TOCLEX se reaplica en cada corrida** (nombre, eslogan, logos y colores del sitio). Lo dejé así porque es lo que hace hoy a propósito y lo que mantiene igual el sitio y el kit de marca. Para la sesión de diseño, si los colores se van a ajustar desde el panel, hay que cambiarlos también en `data/toclex/identity.php` o la próxima corrida los vuelve a poner.
6. **El catálogo base es de ropa** (suéteres, busos, tazas…). Lo dejé en la base porque es el catálogo de las plantillas 3D que vienen con la plataforma; una tienda de otra cosa lo apaga en el panel. Si va a haber licencias sin personalizador, conviene un interruptor para no sembrarlo.
7. **La categoría «Quiénes somos» de TOCLEX tiene la clave `toclex`.** No la pasé a la base con una clave genérica porque mover las entradas de producción no vale el riesgo; la base trae las otras 10 con las mismas claves de TOCLEX.
8. **La portada de TOCLEX** queda lista en `data/toclex/home-page.php` (hoy `null`). Solo entra si la portada no se ha guardado nunca en el editor, y mientras siga así se pone al día en cada corrida. Si el dueño ya la armó en el editor, se respeta.

## Pendientes

- **Lo de TOCLEX que sigue en el código, a propósito:**
  - `config/app.php`: `frontend_url` por defecto `https://toclex.com` en producción. Es la red de seguridad de los enlaces de los correos (restablecer contraseña, pagos, pedidos) si el `.env` de producción no trae `FRONTEND_URL`. Cada licencia nueva debe tener su `FRONTEND_URL`; cuando se confirme que la de TOCLEX lo tiene, el valor por defecto puede pasar a genérico.
  - `web/src/lib/config.ts` (`api.toclex.com`) y las claves de `localStorage` `toclex_*`: cambiarlas cerraría sesiones y borraría consentimientos y carritos guardados.
  - `BrandAssets` (API y web): solo cambia la dirección de los archivos `/brand/toclex-*.png` por su copia nueva; no pone ningún logo.
  - El comando `brand:sync-identity` usa `--license=toclex` si no se dice otra.
  - Las rutas de la guía de WhatsApp y textos de ayuda del panel dicen «tu app»; los comentarios del código con ejemplos de TOCLEX no se ven.
- **Logos neutros:** no hay. Sin logo, la tienda muestra el nombre en texto (encabezado y pie) y el kit de marca queda sin imágenes hasta que el dueño suba las suyas.
- **El arte de las colecciones no viaja en el repo de la API.** En una base nueva de TOCLEX las colecciones se montan con `php artisan collections:import <carpeta> --apply` (o en el panel) y después se corre otra vez `ToclexSeeder`.
- **En una tienda que ya existe** (TOCLEX en local y en producción) no entran los ajustes de licencia nueva: si faltan pagos o legales, se guardan una vez en el panel para que la web deje de mostrar sus valores de reserva.
