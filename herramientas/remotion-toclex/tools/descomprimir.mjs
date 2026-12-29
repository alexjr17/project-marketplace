/**
 * Quita la compresión meshopt (EXT_meshopt_compression) de un .glb de la tienda para abrirlo en
 * Blender. Usa el decodificador de three.js que ya trae el proyecto web; no instala nada.
 *
 *   node tools/descomprimir.mjs <entrada.glb | url> <salida.glb>
 */
import fs from 'node:fs';
import { pathToFileURL } from 'node:url';

const DECODER = 'D:/laragon/www/project-marketplace/web/node_modules/three/examples/jsm/libs/meshopt_decoder.module.js';
const { MeshoptDecoder } = await import(pathToFileURL(DECODER).href);
await MeshoptDecoder.ready;

const [src, dst] = process.argv.slice(2);
if (!src || !dst) { console.error('Uso: node tools/descomprimir.mjs <entrada.glb|url> <salida.glb>'); process.exit(1); }
const input = src.startsWith('http') ? Buffer.from(await (await fetch(src)).arrayBuffer()) : fs.readFileSync(src);

// GLB: cabecera de 12 bytes, trozo JSON y trozo BIN.
if (input.readUInt32LE(0) !== 0x46546c67) throw new Error('No es un .glb');
const jsonLen = input.readUInt32LE(12);
const json = JSON.parse(input.subarray(20, 20 + jsonLen).toString('utf8'));
const binStart = 20 + jsonLen + 8;
const bin = input.subarray(binStart, binStart + input.readUInt32LE(20 + jsonLen));

const parts = [];
let offset = 0;
for (const bv of json.bufferViews ?? []) {
  const ext = bv.extensions?.EXT_meshopt_compression;
  let data;
  if (ext) {
    const source = bin.subarray(ext.byteOffset ?? 0, (ext.byteOffset ?? 0) + ext.byteLength);
    data = new Uint8Array(ext.count * ext.byteStride);
    MeshoptDecoder.decodeGltfBuffer(data, ext.count, ext.byteStride, source, ext.mode, ext.filter ?? 'NONE');
    delete bv.extensions.EXT_meshopt_compression;
    if (!Object.keys(bv.extensions).length) delete bv.extensions;
  } else {
    data = bin.subarray(bv.byteOffset ?? 0, (bv.byteOffset ?? 0) + bv.byteLength);
  }
  bv.buffer = 0;
  bv.byteOffset = offset;
  bv.byteLength = data.length;
  parts.push(Buffer.from(data));
  const pad = (4 - (data.length % 4)) % 4;
  if (pad) parts.push(Buffer.alloc(pad));
  offset += data.length + pad;
}
const newBin = Buffer.concat(parts);
json.buffers = [{ byteLength: newBin.length }];
for (const k of ['extensionsUsed', 'extensionsRequired']) {
  if (json[k]) { json[k] = json[k].filter((e) => e !== 'EXT_meshopt_compression'); if (!json[k].length) delete json[k]; }
}

let jsonBuf = Buffer.from(JSON.stringify(json), 'utf8');
jsonBuf = Buffer.concat([jsonBuf, Buffer.alloc((4 - (jsonBuf.length % 4)) % 4, 0x20)]);
const header = Buffer.alloc(12);
header.writeUInt32LE(0x46546c67, 0); header.writeUInt32LE(2, 4);
header.writeUInt32LE(12 + 8 + jsonBuf.length + 8 + newBin.length, 8);
const chunk = (len, type) => { const b = Buffer.alloc(8); b.writeUInt32LE(len, 0); b.writeUInt32LE(type, 4); return b; };
fs.writeFileSync(dst, Buffer.concat([header, chunk(jsonBuf.length, 0x4e4f534a), jsonBuf, chunk(newBin.length, 0x004e4942), newBin]));
console.log(`OK ${dst} (${(newBin.length / 1048576).toFixed(1)} MB) · extensiones: ${(json.extensionsUsed ?? []).join(', ') || 'ninguna'}`);
