# Despliegue en Hostinger: TOCLEX y otras licencias

Un solo despliegue (la web en `public_html` y la API en `public_html/api`) atiende todas las tiendas.
Cada licencia tiene su base de datos y su carpeta `api-data/<clave>/uploads`. La tienda se elige por el dominio.

| Licencia | Dominio | Base | Archivos |
|---|---|---|---|
| TOCLEX (por defecto) | toclex.com | la del `.env` (`DB_*`) | `api-data/toclex/uploads` |
| Demo | demo.toclex.com | la que crees en hPanel | `api-data/demo/uploads` |
| Siguientes | tienda01.com, … | una por licencia | `api-data/<clave>/uploads` |

## 1. Después de cada push (solo cuando hay migraciones o seeders)

Por SSH, en `domains/toclex.com/public_html/api`:

```
php artisan migrate --force
php artisan optimize:clear
```

Si ya están activadas varias licencias, las migraciones de las demás se corren con:

```
php artisan licenses:migrate
```

Una sola vez, en el push de diciembre de 2026:

```
php artisan db:seed --class=ToclexMarcaSeeder --force
```

Un minuto después del push el cron mueve `api-data/uploads` a `api-data/toclex/uploads`. Para comprobarlo, revisa que exista
`api-data/toclex/uploads` y que ya no esté `api-data/uploads`.

## 2. Activar las licencias (una sola vez)

1. En hPanel → Bases de datos, crea la **base central** (por ejemplo `u542607681_licencias`) con su usuario.
2. Agrega estas líneas al `.env` de la API, escribiéndolas tú en el servidor y nunca por chat:
   ```
   LANDLORD_DB_DATABASE=u542607681_licencias
   LANDLORD_DB_USERNAME=u542607681_licencias
   LANDLORD_DB_PASSWORD=...
   LICENSES_BASE_DOMAIN=toclex.com
   LICENSES_LEGACY_KEY=toclex
   ```
   `LICENSES_LEGACY_KEY` dice qué licencia atiende las direcciones viejas del API, las que no dicen de qué tienda
   son: los webhooks de Wompi, Mercado Pago y Meta configurados antes de las licencias. Cuando esos servicios usen
   `/api/l/toclex/...`, déjala vacía y nada sin tienda se atiende.
3. Corre `php artisan migrate --force` antes. Sin la tabla de la clave, `licenses:install` se detiene. Luego:
   ```
   php artisan config:clear
   php artisan licenses:install
   php artisan config:cache
   ```
   Con esto queda TOCLEX registrada como una licencia más, con el dominio toclex.com y su base marcada con su clave.
   Con varias licencias, ninguna (tampoco TOCLEX) se encuentra por el `.env`: solo por sus dominios registrados.
   Si una base no responde o no es la suya, esa tienda se corta (503) y nunca muestra los datos de otra.

## 3. Licencia con subdominio (demo.toclex.com)

1. En hPanel → Bases de datos, crea la base de la demo (por ejemplo `u542607681_demo`) con su usuario.
2. En hPanel → Dominios → Subdominios, crea `demo`. En **Carpeta personalizada**, pon `public_html`, la misma carpeta de toclex.com.
   Si hPanel no permite usar `public_html`, no crees otra carpeta: avisa para buscar otra forma.
3. En hPanel → SSL, instala el certificado gratis para `demo.toclex.com`.
4. En la app, entra como SuperAdmin a Administración → Licencias → Nueva licencia:
   - clave `demo`, con la base y el usuario del paso 1;
   - «Probar conexión»;
   - migrar y cargar la base genérica;
   - crear su superadmin;
   - agregar el dominio `demo.toclex.com` y darle «Verificar».

   Lo mismo por consola:
   ```
   php artisan licenses:migrate
   php artisan licenses:superadmin demo correo@ejemplo.com
   ```

## 4. Licencia con dominio propio (tienda01.com)

1. Compra o agrega el dominio en Hostinger y apunta su DNS a este servidor. Si está en Hostinger, usa sus nameservers;
   si no, crea un registro A a la IP que muestra el módulo Licencias.
2. En hPanel → Dominios, agrégalo como **dominio aparcado (alias) de toclex.com**, para que sirva la misma carpeta `public_html`.
3. Instala su SSL.
4. Crea la licencia en el módulo como en el paso 3, con el dominio `tienda01.com`. Agrega también `www.tienda01.com`
   si lo vas a usar.

## Qué no hay que tocar

- El cron sigue igual (`.builds/cron.sh`). Las tareas programadas ya corren en todas las licencias activas (`licenses:each`).
- No muevas a mano las carpetas de `api-data`: `deploy.sh` y el cron las mantienen.
- `FRONTEND_URL` no hace falta: sin ella, la API usa toclex.com.
