# Instalar el entorno en otro computador

Qué hay que clonar e instalar para seguir trabajando en Vexa Marketplace (licencia TOCLEX) desde cero, con los agentes y las herramientas de diseño, fotos, videos y prendas 3D.

En el repo van **las instrucciones, los agentes y las herramientas**. Lo que se puede volver a generar (videos renderizados, salidas, pruebas, capturas, `node_modules`) no se sube: abajo dice cómo se regenera.

## 1. Los tres repos

```bash
git clone https://github.com/alexjr17/project-marketplace.git            # raíz: docs, recursos, agentes
cd project-marketplace
git clone https://github.com/alexjr17/project-marketplace-api.git api   # Laravel 12
git clone https://github.com/alexjr17/project-marketplace-web.git web   # React 19
docker compose up -d   # front :5173, API :8000, MariaDB :3307
```

- La raíz trabaja en la rama `entorno-dev`. `api/` y `web/` despliegan a Hostinger con push a `main` (ver `CLAUDE.md`).
- Los datos de prueba y de la licencia salen de los seeders de `api/` (`php artisan db:seed --class=ToclexSeeder`). Las imágenes subidas (`api/public/uploads`) no están en git: las de las colecciones se restauran con los seeders. El arte de DTF de NO GRAVITY está en `recursos/colecciones/coleccion-02/salida/dtf-limpio/`.

## 2. Claude Code: agentes y skills

- **Agentes del proyecto** (`.claude/agents/`): se cargan solos al abrir la carpeta con Claude Code. Son el equipo de TOCLEX: director de colecciones, fotógrafo, estudio de video, campaña, community, atención, auditor de tienda y diseñador de tienda. El mapa está en `docs/licencias/toclex/equipo-agentes.md`.
- **Skills del proyecto** (`.claude/skills/`): `videos-toclex` (reels con Remotion) y `prendas-3d` (prendas con GarmentCode y Blender).
- **Lo que no está aquí** porque es de todos los proyectos del usuario y vive en `~/.claude/`: las instrucciones globales (`CLAUDE.md`), las skills `arquitectura-capas`, `diseno-vistas`, `frontend-design`, `emil-design-eng`, `unslop-es`, `qa-roles`, `browser-automation` y los agentes `auditor-seguridad` y `qa-roles`. Se copian aparte desde el computador de origen.
- **ElevenLabs** (imágenes y video de IA): se conecta como servidor MCP en Claude Code con `/mcp`, con la cuenta del dueño. La llave nunca se pega en el chat ni se guarda en el repo. Gasta créditos: siempre con permiso y monto.

## 3. Python (herramientas de arte, DTF y fotos)

Python 3.10 o más nuevo:

```bash
python -m pip install --user pillow numpy opencv-python fonttools vtracer reportlab
```

- El catálogo de herramientas y para qué sirve cada una está en `recursos/colecciones/herramientas-arte/HERRAMIENTAS.md`.
- Las fuentes libres (OFL) que usan están en `recursos/colecciones/herramientas-arte/fuentes/` y `recursos/colecciones/constructed-spirits/tools/fonts/`.
- Si una herramienta pide algo que no está (scikit-image, SciPy, CairoSVG…), se instala igual con `pip install --user`.

## 4. Videos (Remotion)

El código del estudio de videos está en `herramientas/remotion-toclex/`. La skill `videos-toclex` lo busca en `D:\Remotion\toclex`:

```bash
# Node.js 20 o más nuevo
mkdir -p /d/Remotion && cp -r herramientas/remotion-toclex /d/Remotion/toclex
cd /d/Remotion/toclex
npm install                   # Remotion 4.0.542, React 18.3.1 (trae su propio ffmpeg)
node tools/toclex.mjs datos   # baja marca, productos y fotos de la API pública a public/datos
npx remotion studio src/index.ts
```

- `public/` (fotos, música, 3D) y `out/` (los videos) no están en git. `datos` vuelve a bajar lo de la tienda; los videos se vuelven a renderizar con `npx remotion render`.
- Los reels de campaña aprobados están en los seeders de `api/` (`database/seeders/data/toclex/colecciones/*/campana/`).
- Para subir a la Galería hace falta un token `tgx_…` que el dueño crea en **Administración → Configuración → Conexiones** y guarda él mismo en `%USERPROFILE%\.toclex.env` (`TOCLEX_TOKEN=…`). Nunca va en el repo ni en el chat.
- Antes, las dependencias vivían en `D:\Remotion\bar2d\node_modules`, enlazado. Con el `package.json` de esta carpeta ya no hace falta.

## 5. Prendas 3D (Blender y GarmentCode)

- **Blender 4.5** portátil: se baja de blender.org y se descomprime en `D:\Blender\blender-4.5.17-windows-x64\`. Le hace falta el add-on MPFB 2.0.18 (cuerpos), que se instala desde Blender.
- **GarmentCode** en `D:\herramientas\`:
  ```bash
  git clone https://github.com/maria-korosteleva/GarmentCode.git /d/herramientas/GarmentCode
  ```
  más su entorno de Python (`gc-env`) y los cuerpos (`gc-bodies*`). Los pasos completos están en `recursos/prendas-3d/README.md` y en la skill `prendas-3d`.
- Los modelos 3D de trabajo (`recursos/modelos/`) no están en git porque pesan. Los modelos finales van en `web/public` y en `api/`.

## 6. Qué no está en el repo y cómo se recupera

| Qué | Dónde estaba | Cómo se recupera |
|---|---|---|
| Videos y portadas de campaña | `recursos/colecciones/*/campana/salida-v2/` | En los seeders de `api/`, o se vuelven a renderizar con Remotion |
| Pruebas de arte con IA | `recursos/colecciones/*/pruebas/` | Se vuelven a generar con los prompts guardados en cada colección (gasta créditos) |
| Capturas y exportes de redes | `recursos/marca/contenido-prelanzamiento/` | Con los scripts de su carpeta `fuente/` |
| Láminas y mockups | `laminas-prenda-v2/`, `semitono/`, `tonalidad-clara/` | Con las herramientas de `herramientas-fotos/` y `herramientas-arte/` |
| Imágenes subidas de la tienda | `api/public/uploads` | Con los seeders de la licencia |
