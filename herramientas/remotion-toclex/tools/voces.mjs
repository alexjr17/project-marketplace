// Crea las muestras de referencia del reparto (voces/reparto.json) y una frase de ejemplo por rol.
//
//   node tools/voces.mjs              # los roles que no tienen muestra
//   node tools/voces.mjs oferta marca # solo esos (los rehace)
//
// Muestra: edge-tts (venv de D:\Remotion\bar2d) con la voz 'base' leyendo el texto de su 'estilo'.
// Ejemplo: Chatterbox (D:\laragon\www\chatterbox, modelo latino) clonando esa muestra → voces/locutores/ej-<rol>.wav
import { spawnSync } from 'node:child_process';
import { existsSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { tmpdir } from 'node:os';

const CHATTERBOX = process.env.CHATTERBOX_DIR || 'D:/laragon/www/chatterbox';
const BAR2D = process.env.BAR2D_DIR || 'D:/Remotion/bar2d';
const LOC = join(CHATTERBOX, 'voces', 'locutores');
const rep = JSON.parse(readFileSync('voces/reparto.json', 'utf8'));
const EJEMPLO = {
  anuncio: '¿Todavía usas ropa que no dice nada de ti? Entra a toclex punto com y diseña la tuya.',
  produccion: 'Cada prenda empieza aquí, en el taller. Cortamos, estampamos y revisamos todo antes de enviártela.',
  tutorial: 'Primero eliges tu prenda. Después subes tu diseño, lo acomodas y miras cómo queda en 3D.',
  oferta: '¡Solo este fin de semana, toda la tienda con descuento! Corre, que se acaba.',
  marca: 'Toclex nació de una idea sencilla: que la ropa diga algo de quien la lleva.',
};

const pedidos = process.argv.slice(2);
const roles = Object.entries(rep.roles).filter(([k, r]) => r.base && r.ref && (pedidos.length ? pedidos.includes(k) : !existsSync(join(LOC, `${r.ref}.wav`))));
if (!roles.length) { console.log('Nada que hacer: todos los roles tienen su muestra.'); process.exit(0); }

// 1) Muestras con edge-tts.
const py = `
import asyncio, json, subprocess, sys, edge_tts, imageio_ffmpeg
ff = imageio_ffmpeg.get_ffmpeg_exe()
async def main():
    for ref, voz, rate, texto in json.loads(sys.argv[1]):
        mp3 = ${JSON.stringify(LOC)} + '/' + ref + '.mp3'
        await edge_tts.Communicate(texto, voz, rate=rate).save(mp3)
        subprocess.run([ff, '-y', '-loglevel', 'error', '-i', mp3, '-ac', '1', '-ar', '24000', mp3[:-4] + '.wav'], check=True)
        __import__('os').remove(mp3)
        print('MUESTRA', ref, voz)
asyncio.run(main())
`;
const lista = roles.filter(([, r]) => r.ref !== 'salome' || pedidos.length).map(([, r]) => [r.ref, r.base, rep.estilos[r.estilo].rate, rep.estilos[r.estilo].texto]);
if (lista.length) {
  const r = spawnSync(join(BAR2D, 'tools', '.venv', 'Scripts', 'python.exe'), ['-c', py, JSON.stringify(lista)], { stdio: 'inherit', env: { ...process.env, PYTHONIOENCODING: 'utf-8' } });
  if (r.status !== 0) process.exit(1);
}

// 2) Una frase de ejemplo por rol, clonada (para escuchar en voces/locutores/escuchar.html).
for (const [k, r] of roles) {
  const f = join(tmpdir(), `ej-${k}.json`);
  writeFileSync(f, JSON.stringify([{ id: `ej-${k}`, texto: EJEMPLO[r.estilo], expresividad: r.exag, ritmo: r.ritmo }]));
  const s = spawnSync(join(CHATTERBOX, '.venv', 'Scripts', 'python.exe'), [join(CHATTERBOX, 'estudio', 'narrar.py'), f, LOC, join(LOC, `${r.ref}.wav`)], {
    encoding: 'utf8', env: { ...process.env, PYTHONIOENCODING: 'utf-8' }, maxBuffer: 1 << 24,
  });
  console.log((s.stdout || '').split('\n').find((l) => l.startsWith('NARRADO')) || `! falló ${k}`);
}
