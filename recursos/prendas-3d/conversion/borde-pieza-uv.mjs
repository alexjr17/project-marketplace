// Borde de una pieza cosida encima (el bolsillo canguro) desde la UV del .glb: las aristas que solo tiene un
// triángulo de esa caja UV. Sin ese borde, el editor de patronaje toma la pieza como fondo (costuras.png solo
// trae el pespunte punteado). Correr desde web/ (usa su three):
//   node ../recursos/prendas-3d/conversion/borde-pieza-uv.mjs public/models/buzo-capucha-v2.glb borde.json
// y trazar borde.json sobre <modelo>-costuras.png con el gris y grosor de los demás bordes (2026-12-05).
import fs from 'node:fs';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/examples/jsm/libs/meshopt_decoder.module.js';
const [glbPath, outPath] = process.argv.slice(2);
const data = fs.readFileSync(glbPath);
const loader = new GLTFLoader(); loader.setMeshoptDecoder(MeshoptDecoder);
await MeshoptDecoder.ready;
const gltf = await new Promise((ok, ko) => loader.parse(data.buffer.slice(data.byteOffset, data.byteOffset + data.byteLength), '', ok, ko));
const box = [0.68, 0.29, 0.99, 0.44];
const segs = new Map();
gltf.scene.traverse((o) => {
  if (!o.isMesh) return;
  const g = o.geometry, uv = g.attributes.uv, idx = g.index;
  const n = idx ? idx.count : uv.count;
  const U = (i) => [uv.getX(i), uv.getY(i)];
  for (let t = 0; t < n; t += 3) {
    const tri = [0, 1, 2].map((k) => U(idx ? idx.getX(t + k) : t + k));
    const cu = (tri[0][0] + tri[1][0] + tri[2][0]) / 3, cv = (tri[0][1] + tri[1][1] + tri[2][1]) / 3;
    if (!(cu >= box[0] && cu < box[2] && cv >= box[1] && cv < box[3])) continue;
    for (let e = 0; e < 3; e++) {
      const a = tri[e], b = tri[(e + 1) % 3];
      const ka = a.map((x) => x.toFixed(4)).join(','), kb = b.map((x) => x.toFixed(4)).join(',');
      const key = ka < kb ? ka + '|' + kb : kb + '|' + ka;
      const s = segs.get(key); if (s) s.n++; else segs.set(key, { a, b, n: 1 });
    }
  }
});
const border = [...segs.values()].filter((s) => s.n === 1).map((s) => [s.a, s.b]);
let mn = [9, 9], mx = [-9, -9];
for (const [a, b] of border) for (const p of [a, b]) { mn = [Math.min(mn[0], p[0]), Math.min(mn[1], p[1])]; mx = [Math.max(mx[0], p[0]), Math.max(mx[1], p[1])]; }
fs.writeFileSync(outPath, JSON.stringify(border));
console.log('edges', segs.size, 'border', border.length, 'bbox', mn, mx);
