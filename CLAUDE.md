# Vexa Marketplace

Laravel 12 (api/) + React 19 / TypeScript / Tailwind 3 (web/). Se levanta con `docker compose up -d` (front :5173, API :8000, MariaDB :3307).

## Repos y despliegue
- Para montar todo en otro computador (repos, agentes, skills, herramientas de arte, Remotion, Blender): `docs/INSTALAR-ENTORNO.md`.
- Son tres repos: el raíz (docker-compose, docs, recursos) y `api/` y `web/`, que tienen su propio `.git` y su propio remoto. El raíz ignora `api/` y `web/`; los commits de cada uno se hacen dentro de su carpeta.
- Producción es Hostinger y se despliega solo al hacer push a `main` de `api/` o `web/`. Hostinger sirve el repo tal cual: `web/.htaccess` reescribe a `dist/`, así que `web/dist` se commitea compilado (`npm run build`), y siempre sin source maps.
- Pruebas: en la web, vitest se corre desde `D:\` en mayúscula (con `d:\` fallan todas). En la API: `php -d extension=pdo_sqlite -d extension=sqlite3 vendor/bin/phpunit` (`artisan test` no carga sqlite en Laragon).

## Vistas
- El estándar de diseño de este proyecto es **`web/DESIGN_SYSTEM.md`** con el kit `web/src/components/ui`. Reemplaza al estándar Bootstrap/jQuery de la skill `diseno-vistas`, que no aplica a este front.
- Cada app (Tienda, Administración, POS, Social, Fábrica) tiene su color configurable. En las vistas el acento se escribe con las clases `app-*`, nunca con un color fijo.
- La navegación del panel de Administración vive en `web/src/components/admin/adminNav.ts`.
- Referencia viva de los componentes: `/admin-panel/settings/design-system`.

## Backend
- Las capas de la skill `arquitectura-capas` se traducen así en Laravel: Route (con middleware `permission:`) → Controller (valida y responde) → Service en `app/Services` (reglas de negocio y transacciones) → Model Eloquent. Lo nuevo va en su capa aunque el módulo viejo lo tenga todo en el controlador.
- Cambios de base de datos: migraciones de Laravel en `api/database/migrations`.
