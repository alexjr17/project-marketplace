#!/usr/bin/env node
/**
 * Prueba de carga de la tienda: sube de a poco los usuarios virtuales a la vez y mide, en cada
 * escalón, peticiones por segundo, tiempos (p50/p95/p99) y errores. Sirve para confirmar cuántos
 * usuarios a la vez aguanta el sistema (Configuración → Rendimiento lo estima con la ley de Little).
 *
 * Uso:
 *   node tools/prueba-carga.mjs                                   # localhost (docker compose)
 *   node tools/prueba-carga.mjs --api http://localhost:8000/api --web http://localhost:5173 --max 50 --step 5 --seconds 20
 *   node tools/prueba-carga.mjs --api https://api.toclex.com/api --web https://toclex.com --yes-produccion
 *
 * Cada usuario virtual hace lo que hace un visitante: abre la página, pide la configuración, el
 * catálogo, un producto y las plantillas, con una pausa de 1 a 3 s entre pasos. Solo hace GET.
 *
 * OJO con producción: la carga es real (consume ancho de banda y procesos del plan, y el hosting
 * puede bloquear la IP). Hazlo a una hora sin clientes, con --max bajo, y avisa al hosting si hace falta.
 */

const args = Object.fromEntries(process.argv.slice(2).reduce((acc, a, i, all) => {
  if (a.startsWith('--')) acc.push([a.slice(2), all[i + 1] && !all[i + 1].startsWith('--') ? all[i + 1] : true]);
  return acc;
}, []));

const API = String(args.api ?? 'http://localhost:8000/api').replace(/\/$/, '');
const WEB = String(args.web ?? 'http://localhost:5173').replace(/\/$/, '');
const MAX = Number(args.max ?? 30);
const STEP = Number(args.step ?? 5);
const SECONDS = Number(args.seconds ?? 20);
const STOP_P95 = Number(args['stop-p95'] ?? 3000);
const STOP_ERRORS = Number(args['stop-errors'] ?? 5);

const isLocal = (u) => /^https?:\/\/(localhost|127\.0\.0\.1|\[::1\]|host\.docker\.internal)(:|\/|$)/.test(u);
if ((!isLocal(API) || !isLocal(WEB)) && !args['yes-produccion']) {
  console.error(`\n⚠  ${API} / ${WEB} no es local.\n   Esta prueba genera carga real. Si es a propósito, agrega --yes-produccion (y usa --max bajo, a una hora sin clientes).\n`);
  process.exit(1);
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const pick = (arr) => arr[Math.floor(Math.random() * arr.length)];

async function hit(url, stats) {
  const t0 = performance.now();
  try {
    const res = await fetch(url, { headers: { accept: url.startsWith(API) ? 'application/json' : 'text/html', 'user-agent': 'vexa-prueba-carga' } });
    const buf = await res.arrayBuffer();
    stats.bytes += buf.byteLength;
    stats.times.push(performance.now() - t0);
    if (res.status >= 500 || res.status === 429) stats.errors[res.status] = (stats.errors[res.status] ?? 0) + 1;
    return res.ok && url.startsWith(API) ? JSON.parse(Buffer.from(buf).toString('utf8') || 'null') : null;
  } catch (e) {
    stats.times.push(performance.now() - t0);
    stats.errors.red = (stats.errors.red ?? 0) + 1;
    return null;
  }
}

/** Datos para que los usuarios virtuales visiten páginas reales. */
async function discover() {
  const stats = { times: [], bytes: 0, errors: {} };
  const products = await hit(`${API}/products?limit=20`, stats);
  const list = products?.data?.data ?? products?.data ?? [];
  if (stats.errors.red) {
    console.error(`\nNo se pudo conectar con ${API}. ¿Está levantado el sistema? (docker compose up -d)\n`);
    process.exit(1);
  }
  const slugs = (Array.isArray(list) ? list : []).map((p) => p.id ?? p.slug).filter(Boolean);
  return { slugs };
}

async function visitor(until, stats, site) {
  while (performance.now() < until) {
    await hit(`${WEB}/`, stats);
    await hit(`${API}/settings/public`, stats);
    await sleep(1000 + Math.random() * 2000);
    if (performance.now() >= until) break;
    await hit(`${API}/products?limit=24`, stats);
    await sleep(1000 + Math.random() * 2000);
    if (site.slugs.length && performance.now() < until) {
      await hit(`${API}/products/${encodeURIComponent(pick(site.slugs))}`, stats);
      await sleep(1000 + Math.random() * 2000);
    }
    if (performance.now() < until) await hit(`${API}/templates`, stats);
    await sleep(1000 + Math.random() * 2000);
  }
}

const pct = (sorted, p) => (sorted.length ? sorted[Math.min(sorted.length - 1, Math.ceil(sorted.length * p) - 1)] : 0);

const site = await discover();
console.log(`\nPrueba de carga → web ${WEB} · api ${API}`);
console.log(`Escalones de ${STEP} usuarios hasta ${MAX}, ${SECONDS} s cada uno. Se detiene si p95 > ${STOP_P95} ms o errores > ${STOP_ERRORS} %.\n`);
console.log('Usuarios | Pet./s | p50 ms | p95 ms | p99 ms | Errores | Datos');
console.log('---------|--------|--------|--------|--------|---------|------');

const rows = [];
for (let users = STEP; users <= MAX; users += STEP) {
  const stats = { times: [], bytes: 0, errors: {} };
  const until = performance.now() + SECONDS * 1000;
  await Promise.all(Array.from({ length: users }, (_, i) => sleep(i * 50).then(() => visitor(until, stats, site))));
  const t = stats.times.sort((a, b) => a - b);
  const errs = Object.values(stats.errors).reduce((a, b) => a + b, 0);
  const errPct = t.length ? (errs / t.length) * 100 : 0;
  const row = { users, rps: t.length / SECONDS, p50: pct(t, 0.5), p95: pct(t, 0.95), p99: pct(t, 0.99), errPct, mb: stats.bytes / 1048576, errors: stats.errors };
  rows.push(row);
  console.log(`${String(users).padStart(8)} | ${row.rps.toFixed(1).padStart(6)} | ${row.p50.toFixed(0).padStart(6)} | ${row.p95.toFixed(0).padStart(6)} | ${row.p99.toFixed(0).padStart(6)} | ${(errPct.toFixed(1) + ' %').padStart(7)} | ${row.mb.toFixed(1)} MB${errs ? ' ' + JSON.stringify(stats.errors) : ''}`);
  if (row.p95 > STOP_P95 || errPct > STOP_ERRORS) {
    console.log(`\nSe detuvo en ${users} usuarios: ${row.p95 > STOP_P95 ? `p95 de ${row.p95.toFixed(0)} ms` : `${errPct.toFixed(1)} % de errores`}.`);
    break;
  }
}

const ok = rows.filter((r) => r.p95 <= 1500 && r.errPct < 1).pop();
console.log(ok
  ? `\nResultado: se comporta bien hasta ${ok.users} usuarios a la vez (p95 ${ok.p95.toFixed(0)} ms, ${ok.rps.toFixed(1)} pet./s).`
  : '\nResultado: ningún escalón quedó con p95 ≤ 1.500 ms y menos de 1 % de errores.');
console.log('Compáralo con la estimación de Configuración → Rendimiento del panel.\n');
