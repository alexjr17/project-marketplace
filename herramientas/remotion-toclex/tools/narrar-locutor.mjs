// Narra las frases "voz" de un guion con el programa de los videos de reflexión (D:\Remotion\bar2d,
// tools/narrar_cb.py): voz de locutor del reparto, emoción por línea y cada toma verificada con Whisper.
//
//   node tools/narrar-locutor.mjs guiones/<nombre>.json
//
// En el guion: "locutor": "narrador" | "narradora" (o cualquier voz de bar2d/voces/reparto.json) y, en cada
// escena, "emocion": "intensa" | "alegre" | "normal" | "calma" | {"exag": 0.7, "cfg": 0.4}.
// Deja los mp3 en public/voz/<nombre>-<locutor>/ y escribe vozAudio y vozSegundos en cada escena.
// bar2d guarda caché: re-correr solo narra lo que cambió.
import { spawnSync } from 'node:child_process';
import { copyFileSync, existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { basename, join, resolve } from 'node:path';

const BAR2D = process.env.BAR2D_DIR || 'D:/Remotion/bar2d';
const archivo = process.argv[2];
if (!archivo) { console.error('Uso: node tools/narrar-locutor.mjs guiones/<nombre>.json'); process.exit(1); }
const nombre = basename(archivo, '.json');
const guion = JSON.parse(readFileSync(archivo, 'utf8'));
const locutor = guion.locutor || 'narrador';
const slug = `toclex-${nombre}-${locutor}`;

const escenas = guion.escenas.filter((e) => e.voz?.trim());
const lineas = escenas.map((e) => {
  const l = [locutor, e.voz.trim(), 0];
  if (e.emocion) l.push(e.emocion);
  return l;
});
const g2 = join(BAR2D, 'guiones', `${slug}.json`);
writeFileSync(g2, JSON.stringify({ slug, inicio: 0, lineas }, null, 1));

console.log(`Narrando ${lineas.length} frase(s) con "${locutor}" (programa de reflexión, ~1 min por frase nueva)...`);
const r = spawnSync(join(BAR2D, 'tools', '.venv-tts', 'Scripts', 'python.exe'), [join(BAR2D, 'tools', 'narrar_cb.py'), g2], {
  cwd: BAR2D, stdio: ['ignore', 'inherit', 'inherit'], env: { ...process.env, PYTHONIOENCODING: 'utf-8' },
});
if (r.status !== 0) { console.error('Falló la narración.'); process.exit(1); }

const narr = JSON.parse(readFileSync(join(BAR2D, 'src', slug, 'narracion.json'), 'utf8'));
const carpeta = resolve('public', 'voz', `${nombre}-${locutor}`);
mkdirSync(carpeta, { recursive: true });
let k = 0;
for (const e of guion.escenas) {
  if (!e.voz?.trim()) { delete e.vozAudio; delete e.vozSegundos; continue; }
  const f = narr.frases[k++];
  const destino = join(carpeta, `${String(f.i).padStart(2, '0')}.mp3`);
  copyFileSync(join(BAR2D, 'public', f.archivo), destino);
  e.vozAudio = `voz/${nombre}-${locutor}/${String(f.i).padStart(2, '0')}.mp3`;
  e.vozSegundos = f.dur;
}
writeFileSync(archivo, JSON.stringify(guion, null, 2) + '\n');
const total = escenas.reduce((a, e) => a + (e.vozSegundos || 0), 0);
console.log(`Listo: ${escenas.length} escena(s) con "${locutor}", ${total.toFixed(1)} s de voz.`);
if (!existsSync(carpeta)) process.exit(1);
