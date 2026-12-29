#!/usr/bin/env node
/**
 * Puente con la tienda TOCLEX para los videos de Remotion.
 *
 *   node tools/toclex.mjs datos
 *       Marca, web, redes y productos reales (solo datos públicos de la tienda) → public/datos/
 *   node tools/toclex.mjs galeria
 *       Lo que ya está en la Galería (títulos, textos, productos y fechas), para no repetir.
 *   node tools/toclex.mjs subir out/x.mp4 --titulo "…" [--texto "…"] [--hashtags a,b] [--productos 3,8]
 *       Sube el video a Social Media → Galería con el token de subida creado en Administración → Configuración → Conexiones.
 *
 * Acceso: TOCLEX_TOKEN (tgx_…) en %USERPROFILE%\.toclex.env o en el entorno. Ese token solo sirve
 * para subir a la Galería. TOCLEX_API y TOCLEX_WEB cambian el servidor (por defecto producción).
 * El token nunca se imprime.
 */
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const DATOS = path.join(ROOT, 'public', 'datos');
const ENV_FILE = path.join(os.homedir(), '.toclex.env');
const MAX_MB = 100;

function loadEnv() {
  const env = {};
  if (fs.existsSync(ENV_FILE)) {
    for (const line of fs.readFileSync(ENV_FILE, 'utf8').split(/\r?\n/)) {
      const m = line.match(/^\s*([A-Z_]+)\s*=\s*(.*?)\s*$/);
      if (m) env[m[1]] = m[2].replace(/^["']|["']$/g, '');
    }
  }
  for (const k of ['TOCLEX_API', 'TOCLEX_WEB', 'TOCLEX_TOKEN']) if (process.env[k]) env[k] = process.env[k];
  return env;
}
const ENV = loadEnv();
const API = (ENV.TOCLEX_API || 'https://api.toclex.com/api').replace(/\/+$/, '');
const WEB = (ENV.TOCLEX_WEB || 'https://toclex.com').replace(/\/+$/, '');

function fail(msg) { console.error(`✗ ${msg}`); process.exit(1); }
const getJson = async (url) => { const r = await fetch(url, { headers: { Accept: 'application/json' } }); if (!r.ok) fail(`GET ${url} → ${r.status}`); return r.json(); };

/** Guarda una imagen (data:, http o ruta relativa) en public/datos y devuelve la ruta para staticFile(). */
async function saveImage(src, name, base = API.replace(/\/api$/, '')) {
  if (!src) return null;
  try {
    let buf, ext = 'png';
    if (src.startsWith('data:')) {
      const m = src.match(/^data:image\/(\w+);base64,(.*)$/s);
      if (!m) return null;
      ext = m[1] === 'jpeg' ? 'jpg' : m[1];
      buf = Buffer.from(m[2], 'base64');
    } else {
      const url = src.startsWith('http') ? src : `${base}${src.startsWith('/') ? '' : '/'}${src}`;
      const r = await fetch(url);
      if (!r.ok) return null;
      const type = r.headers.get('content-type') || '';
      if (!type.startsWith('image/')) return null;
      ext = type.includes('jpeg') ? 'jpg' : type.includes('webp') ? 'webp' : 'png';
      buf = Buffer.from(await r.arrayBuffer());
    }
    const file = `${name}.${ext}`;
    fs.writeFileSync(path.join(DATOS, file), buf);
    return `datos/${file}`;
  } catch { return null; }
}

const handleOf = (url) => {
  if (!url) return null;
  const s = String(url).trim().replace(/\/+$/, '');
  if (/^\+?\d[\d\s-]+$/.test(s)) return s.replace(/\s|-/g, '');
  const m = s.match(/(?:instagram|tiktok|facebook|x|twitter|youtube|pinterest|linkedin)\.com\/(?:@)?([^/?#]+)/i);
  if (m && !/profile\.php/i.test(m[1])) return m[1].replace(/^@/, '');
  return s.startsWith('@') ? s.slice(1) : null;
};
const siteOf = (url) => (url ? String(url).replace(/^https?:\/\//, '').replace(/^www\./, '').replace(/\/+$/, '') : null);

async function datos() {
  fs.rmSync(DATOS, { recursive: true, force: true });
  fs.mkdirSync(DATOS, { recursive: true });
  const settings = (await getJson(`${API}/settings/public`)).data ?? {};
  const g = settings.general ?? {};
  const colors = { ...(g.brandColors ?? {}), ...(settings.appearance?.brandColors ?? {}) };
  const links = g.socialLinks ?? {};
  const nombre = g.siteName || 'TOCLEX';
  const redes = ['instagram', 'tiktok', 'facebook', 'youtube', 'twitter', 'pinterest', 'linkedin']
    .filter((k) => links[k])
    // Facebook con "profile.php?id=" no tiene @: se muestra con el nombre de la marca.
    .map((k) => ({ red: k, usuario: handleOf(links[k]) ?? nombre.toLowerCase() }));
  const logos = {
    completo: await saveImage(g.logo || '/brand/toclex-logo.png', 'logo', WEB),
    completoOscuro: await saveImage(g.logoOnDark || '/brand/toclex-logo-light.png', 'logo-oscuro', WEB),
    icono: await saveImage('/brand/toclex-icon.png', 'icono', WEB),
    iconoOscuro: await saveImage('/brand/toclex-icon-light.png', 'icono-oscuro', WEB),
    palabra: await saveImage('/brand/toclex-wordmark.png', 'palabra', WEB),
    palabraOscuro: await saveImage('/brand/toclex-wordmark-light.png', 'palabra-oscuro', WEB),
  };
  const marca = {
    nombre, lema: g.slogan ?? '', descripcion: g.siteDescription ?? '',
    colores: { primario: colors.primary ?? '#1F1D1E', papel: settings.appearance?.headerBgColor ?? '#F3F3EE', secundario: colors.secondary ?? '#747474', acento: colors.accent ?? '#ABD04C' },
    logos,
    web: siteOf(g.website) ?? siteOf(WEB),
    redes,
    whatsapp: links.whatsapp ? handleOf(links.whatsapp) : null,
  };
  fs.writeFileSync(path.join(DATOS, 'marca.json'), JSON.stringify(marca, null, 2));

  const productos = [];
  for (let page = 1, pages = 1; page <= pages && page <= 10; page++) {
    const j = await getJson(`${API}/products?limit=100&page=${page}`);
    pages = j.pagination?.totalPages ?? 1;
    for (const p of j.data ?? []) {
      if (p.isActive === false) continue;
      productos.push({
        id: p.id, nombre: p.name, slug: p.slug, categoria: p.categoryName, descripcion: p.description,
        precio: p.hasDiscount ? p.salePrice : p.basePrice, precioAntes: p.hasDiscount ? p.basePrice : null,
        descuento: p.hasDiscount && p.discountType === 'percent' ? p.discountValue : null,
        imagen: await saveImage(p.images?.front, `p${p.id}`),
        espalda: await saveImage(p.images?.back, `p${p.id}-espalda`),
      });
    }
  }
  fs.writeFileSync(path.join(DATOS, 'productos.json'), JSON.stringify(productos, null, 2));

  // Modelos 3D (catálogo público de la web) y las prendas personalizables que los usan.
  const modelos = await fetch(`${WEB}/models/catalogo.json`).then((r) => (r.ok ? r.json() : [])).catch(() => []);
  const abs = (u) => (u ? `${WEB}${u}` : null);
  fs.writeFileSync(path.join(DATOS, 'modelos3d.json'), JSON.stringify(modelos.map((m) => ({ ...m, glb: abs(m.glb), foto: abs(m.foto), caminando: abs(m.caminando) })), null, 2));
  const plantillas = ((await getJson(`${API}/templates/public`)).data ?? []).filter((t) => t.isActive !== false);
  const personalizables = [];
  for (const t of plantillas) {
    const m = modelos.find((x) => x.key === t.model3d);
    personalizables.push({
      id: t.id, nombre: t.name, slug: t.slug, tipo: t.typeName, categoria: t.categoryName, precioDesde: t.basePrice,
      colores: (t.colors ?? []).map((c) => ({ nombre: c.name, hex: c.hexCode })),
      modelo3d: t.model3d ?? null, glb: abs(m?.glb), caminando: abs(m?.caminando),
      foto3d: m?.foto ? await saveImage(m.foto, `m-${t.model3d}`, WEB) : null,
    });
  }
  fs.writeFileSync(path.join(DATOS, 'personalizables.json'), JSON.stringify(personalizables, null, 2));

  console.log(`✓ ${marca.nombre} · web ${marca.web} · redes: ${redes.map((r) => `${r.red} @${r.usuario}`).join(', ') || 'ninguna'}`);
  console.log(`✓ ${productos.length} productos (${productos.filter((p) => p.imagen).length} con foto) en public/datos/productos.json`);
  for (const p of productos) console.log(`  ${String(p.id).padStart(4)}  ${p.nombre} · $${p.precio?.toLocaleString('es-CO')}${p.descuento ? ` (-${p.descuento}%)` : ''}${p.imagen ? '' : ' · SIN FOTO'}${p.espalda ? ' · con espalda' : ''}`);
  console.log(`✓ ${personalizables.length} personalizables con modelo 3D en public/datos/personalizables.json (${modelos.length} modelos en modelos3d.json)`);
  for (const t of personalizables) console.log(`  T${String(t.id).padStart(3)}  ${t.nombre} · 3D ${t.modelo3d ?? '—'} · desde $${t.precioDesde?.toLocaleString('es-CO')} · ${t.colores.map((c) => c.nombre).join('/')}${t.foto3d ? '' : ' · sin foto del 3D'}`);
}

function arg(name, def = null) { const i = process.argv.indexOf(`--${name}`); return i > 0 ? process.argv[i + 1] : def; }

/** El token de subida (solo Galería). Solo viaja por HTTPS, o a localhost en pruebas. */
function tokenOrFail() {
  const token = ENV.TOCLEX_TOKEN;
  if (!token || !/^tgx_[0-9a-f]{64}$/.test(token)) fail(`Falta el token de subida: créalo en Administración → Configuración → Conexiones → "Subir videos a la Galería" y guárdalo en ${ENV_FILE} como TOCLEX_TOKEN=…`);
  const origin = API.replace(/\/api$/, '');
  if (!origin.startsWith('https://') && !/^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/.test(origin)) fail('El token solo se envía por HTTPS (o a localhost para pruebas).');
  return token;
}

async function galeria() {
  const r = await fetch(`${API}/gallery/items`, { headers: { Accept: 'application/json', Authorization: `Bearer ${tokenOrFail()}` } });
  if (r.status === 401) fail('El token no es válido, venció o fue revocado. Crea otro en Administración → Configuración → Conexiones.');
  if (!r.ok) fail(`No se pudo leer la galería (${r.status})`);
  const items = (await r.json()).data ?? [];
  if (!items.length) { console.log('La galería está vacía.'); return; }
  for (const i of items) {
    console.log(`#${i.id}  ${String(i.createdAt).slice(0, 10)}  ${i.title}${i.sourceIds?.length ? `  · productos ${i.sourceIds.join(',')}` : ''}`);
    if (i.caption) console.log(`      ${i.caption.replace(/\s+/g, ' ').slice(0, 110)}`);
  }
}

async function subir() {
  const file = process.argv[3];
  if (!file || !fs.existsSync(file)) fail('Uso: subir <video.mp4> --titulo "…" [--texto "…"] [--hashtags a,b] [--productos 1,2]');
  const token = tokenOrFail();
  const mb = fs.statSync(file).size / 1048576;
  if (mb > MAX_MB) fail(`El video pesa ${mb.toFixed(1)} MB y el límite es ${MAX_MB} MB.`);
  const ids = (arg('productos') ?? '').split(',').map((x) => Number(x.trim())).filter((n) => n > 0);
  const form = new FormData();
  form.append('title', (arg('titulo') ?? path.basename(file, path.extname(file))).slice(0, 120));
  form.append('caption', (arg('texto') ?? '').slice(0, 2200));
  form.append('hashtags', JSON.stringify((arg('hashtags') ?? '').split(',').map((h) => h.trim()).filter(Boolean)));
  form.append('sourceIds', JSON.stringify(ids));
  form.append('media', await fs.openAsBlob(file, { type: 'video/mp4' }), path.basename(file));
  const r = await fetch(`${API}/gallery/upload`, { method: 'POST', headers: { Accept: 'application/json', Authorization: `Bearer ${token}` }, body: form });
  const j = await r.json().catch(() => ({}));
  if (r.status === 401) fail('El token no es válido, venció o fue revocado. Crea otro en Administración → Configuración → Conexiones.');
  if (r.status === 429) fail('Demasiadas subidas seguidas: espera un minuto.');
  if (!r.ok) fail(`Subida rechazada (${r.status}): ${j.message ?? ''} ${j.errors ? JSON.stringify(j.errors) : ''}`);
  // Registro local de lo publicado (además del historial del servidor: node tools/toclex.mjs galeria).
  fs.appendFileSync(path.join(ROOT, 'guiones', 'registro.jsonl'), JSON.stringify({ id: j.data.id, fecha: new Date().toISOString(), titulo: j.data.title, video: path.basename(file), guion: arg('guion'), productos: ids, servidor: API }) + '\n');
  console.log(`✓ En la Galería: #${j.data.id} "${j.data.title}" (${mb.toFixed(1)} MB). Social Media → Galería.`);
}

const cmd = process.argv[2];
if (cmd === 'datos') await datos();
else if (cmd === 'subir') await subir();
else if (cmd === 'galeria') await galeria();
else fail('Comandos: datos | galeria | subir <video.mp4> --titulo "…"');
