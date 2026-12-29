// Narra las frases "voz" de un guion con Chatterbox local (D:\laragon\www\chatterbox, modelo latino).
//
//   node tools/narrar.mjs guiones/<nombre>.json
//
// La voz sale del reparto (voces/reparto.json): "locutor": "<rol>" en el guion (por defecto anuncio-mujer;
// "mi-voz" = la grabación del usuario). Cada escena puede llevar "emocion": intensa | alegre | normal | calma.
// Deja los audios en public/voz/<nombre>/ y escribe en el guion vozAudio y vozSegundos de cada escena.
// Solo vuelve a narrar las frases que cambiaron (o si cambió la voz o la emoción).
import { createHash } from 'node:crypto';
import { spawnSync } from 'node:child_process';
import { copyFileSync, existsSync, mkdirSync, readdirSync, readFileSync, statSync, writeFileSync } from 'node:fs';
import { basename, join, resolve } from 'node:path';
import { tmpdir } from 'node:os';

const CHATTERBOX = process.env.CHATTERBOX_DIR || 'D:/laragon/www/chatterbox';
const archivo = process.argv[2];
if (!archivo) { console.error('Uso: node tools/narrar.mjs guiones/<nombre>.json'); process.exit(1); }
const nombre = basename(archivo, '.json');
const guion = JSON.parse(readFileSync(archivo, 'utf8'));
const REP = JSON.parse(readFileSync('voces/reparto.json', 'utf8'));
const rol = guion.locutor || 'anuncio-mujer';
const datosRol = rol === 'mi-voz' ? { ref: null, exag: 0.55, ritmo: 0.5 } : REP.roles[rol];
if (!datosRol) { console.error(`El locutor "${rol}" no está en voces/reparto.json (${Object.keys(REP.roles).join(', ')}).`); process.exit(1); }
const VOZ = datosRol.ref ? join(CHATTERBOX, 'voces', 'locutores', `${datosRol.ref}.wav`) : join(CHATTERBOX, 'voces', 'mi-voz.wav');
if (!existsSync(VOZ)) {
  console.error(`Falta la muestra de la voz "${rol}" (${VOZ}). Corre: node tools/voces.mjs ${rol}`);
  process.exit(1);
}
const params = (e) => ({ ...{ exag: datosRol.exag, ritmo: datosRol.ritmo }, ...(typeof e.emocion === 'object' ? e.emocion : REP.emociones[e.emocion] || {}) });
const carpeta = resolve('public', 'voz', nombre);
mkdirSync(carpeta, { recursive: true });

// Si cambia la voz o el acento (modelo latino descargado), se vuelve a narrar.
const latam = existsSync(join(CHATTERBOX, 'modelos', 'latam', 't3_es_mx_latam.safetensors')) || existsSync(join(CHATTERBOX, 'modelos', 'hub', 'models--ResembleAI--Chatterbox-Multilingual-es-mx-latam'));
const firmaVoz = `${rol}-${statSync(VOZ).size}-${statSync(VOZ).mtimeMs}-${latam ? 'latam' : 'mtl'}`;
const pendientes = [];
const previas = existsSync(join(carpeta, 'todas.json')) ? JSON.parse(readFileSync(join(carpeta, 'todas.json'), 'utf8')) : {};
for (const e of guion.escenas) {
  if (!e.voz?.trim()) { delete e.vozAudio; delete e.vozSegundos; continue; }
  // El audio depende solo de la frase y de la voz: mover o agregar escenas no obliga a narrar de nuevo.
  const pr = params(e);
  const id = createHash('sha1').update(e.voz + firmaVoz + JSON.stringify(pr)).digest('hex').slice(0, 8);
  e._id = id;
  if (existsSync(join(carpeta, `${id}.wav`))) continue;
  const vieja = readdirSync(carpeta).find((f) => f.endsWith(`-${id}.wav`));
  if (vieja && previas[vieja.slice(0, -4)]) {
    copyFileSync(join(carpeta, vieja), join(carpeta, `${id}.wav`));
    previas[id] = previas[vieja.slice(0, -4)];
    continue;
  }
  pendientes.push({ id, texto: e.voz.trim(), expresividad: pr.exag, ritmo: pr.ritmo });
}
writeFileSync(join(carpeta, 'todas.json'), JSON.stringify(previas));

let dur = {};
const durArchivo = join(carpeta, 'duraciones.json');
if (pendientes.length) {
  const lista = join(tmpdir(), `narrar-${nombre}.json`);
  writeFileSync(lista, JSON.stringify(pendientes));
  console.log(`Narrando ${pendientes.length} frase(s) con "${rol}" (CPU, ~1 min por frase)...`);
  const r = spawnSync(join(CHATTERBOX, '.venv', 'Scripts', 'python.exe'), [join(CHATTERBOX, 'estudio', 'narrar.py'), lista, carpeta, VOZ], {
    stdio: ['ignore', 'pipe', 'inherit'], encoding: 'utf8', env: { ...process.env, PYTHONIOENCODING: 'utf-8' }, maxBuffer: 1 << 24,
  });
  process.stdout.write((r.stdout || '').split('\n').filter((l) => l.startsWith('NARRADO') || l.startsWith('NARRAR_OK')).join('\n') + '\n');
  if (r.status !== 0) { console.error('Falló la narración.'); process.exit(1); }
  const nuevas = JSON.parse(readFileSync(durArchivo, 'utf8'));
  const viejas = existsSync(join(carpeta, 'todas.json')) ? JSON.parse(readFileSync(join(carpeta, 'todas.json'), 'utf8')) : {};
  dur = { ...viejas, ...nuevas };
} else if (existsSync(join(carpeta, 'todas.json'))) {
  dur = JSON.parse(readFileSync(join(carpeta, 'todas.json'), 'utf8'));
}
writeFileSync(join(carpeta, 'todas.json'), JSON.stringify(dur));

for (const e of guion.escenas) {
  if (!e._id) continue;
  e.vozAudio = `voz/${nombre}/${e._id}.wav`;
  e.vozSegundos = dur[e._id];
  delete e._id;
}
writeFileSync(archivo, JSON.stringify(guion, null, 2) + '\n');
const total = guion.escenas.reduce((a, e) => a + (e.vozSegundos || 0), 0);
console.log(`Listo: ${guion.escenas.filter((e) => e.vozAudio).length} escena(s) narradas, ${total.toFixed(1)} s de voz.`);
