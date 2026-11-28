// Agrega los cuadros del paso como formas (morph targets) al modelo quieto. Uso: node morphs.mjs base.glb cuadros.bin salida.glb
import { NodeIO } from '@gltf-transform/core';
import fs from 'node:fs';
const [base, bin, out] = process.argv.slice(2);
const io = new NodeIO();
const doc = await io.read(base);
const prim = doc.getRoot().listMeshes()[0].listPrimitives()[0];
const pos = prim.getAttribute('POSITION');
const rest = pos.getArray();
const n = pos.getCount();
const all = new Float32Array(fs.readFileSync(bin).buffer.slice(0));
const frames = all.length / (n * 3);
if (!Number.isInteger(frames)) throw new Error(`los cuadros no calzan con el modelo: ${all.length} / ${n * 3}`);
const buffer = doc.getRoot().listBuffers()[0];
const mesh = doc.getRoot().listMeshes()[0];
const weights = [];
for (let f = 0; f < frames; f++) {
  const d = new Float32Array(n * 3);
  for (let i = 0; i < n * 3; i++) d[i] = all[f * n * 3 + i] - rest[i];
  const acc = doc.createAccessor().setType('VEC3').setArray(d).setBuffer(buffer);
  prim.addTarget(doc.createPrimitiveTarget().setAttribute('POSITION', acc));
  weights.push(0);
}
mesh.setWeights(weights);
await io.write(out, doc);
console.log('formas', frames, 'vértices', n);
