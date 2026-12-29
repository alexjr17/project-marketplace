// Render por lotes con un solo bundle (reels v2 de campaña, dic-2026).
// node tools/lote-v2.mjs <trabajos.json>   trabajos: [{ id, props, out, still?: true, scale?, frame? , crf? }]
import { bundle } from '@remotion/bundler';
import { renderMedia, renderStill, selectComposition } from '@remotion/renderer';
import fs from 'node:fs';
import path from 'node:path';

const trabajos = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const serveUrl = await bundle({ entryPoint: path.resolve('src/index.ts') });
for (const t of trabajos) {
  const ini = Date.now();
  fs.mkdirSync(path.dirname(t.out), { recursive: true });
  const composition = await selectComposition({ serveUrl, id: t.id, inputProps: t.props ?? {} });
  if (t.still) {
    await renderStill({ composition, serveUrl, output: t.out, inputProps: t.props ?? {}, frame: t.frame ?? 0, scale: t.scale ?? 1, ...(t.out.endsWith('.png') ? { imageFormat: 'png' } : { imageFormat: 'jpeg', jpegQuality: 92 }) });
  } else {
    await renderMedia({ composition, serveUrl, codec: 'h264', outputLocation: t.out, inputProps: t.props ?? {}, crf: t.crf ?? 20, scale: t.scale ?? 1, frameRange: t.frames ?? undefined, concurrency: t.concurrency ?? 6 });
  }
  console.log('listo', t.out, ((Date.now() - ini) / 1000).toFixed(0) + ' s');
}
