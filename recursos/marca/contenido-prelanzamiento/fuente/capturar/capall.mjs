// Todas las capturas del personalizador (camiseta básica) con el diseño en el pecho.
// Borde superior del diseño a 8 cm bajo el cuello (pauta de impresión), centrado en el esternón; tinta de 22 cm de ancho (frente mediano, talla L).
import { readFileSync } from 'node:fs'
import { hook, stageBox } from './lib.mjs'
const EJ = 'D:/laragon/www/project-marketplace/recursos/marca/contenido-prelanzamiento/fuente/ejemplos/'
const OUT = 'C:/Users/Kondory/AppData/Local/Temp/claude/s/391010480400/scratchpad/cap/raw/'
const URL = 'http://localhost:5173/personaliza/sueter-basico-personalizable'
const POS = { x: 50.07 }
const Y = { 'dhazlo.png': 38.18, 'dhazlo-osc.png': 38.18, 'd2027.png': 37.35, 'd2027-osc.png': 37.35 }
const W = { 'dhazlo.png': 11.90, 'dhazlo-osc.png': 11.90, 'd2027.png': 11.77, 'd2027-osc.png': 11.77 }
const ONLY = process.env.ONLY || 'kmg'

async function open(browser, opts) {
  const { clock, ...o } = opts
  const ctx = await browser.newContext({ locale: 'es-CO', ...o })
  const p = await ctx.newPage()
  await p.goto(URL, { waitUntil: 'networkidle', timeout: 90000 })
  await p.waitForFunction(() => !!document.querySelector('canvas'), null, { timeout: 90000 })
  await p.evaluate(() => localStorage.setItem('customizer.backdrop', 'claro'))
  await p.reload({ waitUntil: 'networkidle' })
  await p.waitForFunction(() => !!document.querySelector('canvas'), null, { timeout: 90000 })
  await p.waitForTimeout(5000)
  if (opts.clock) await p.clock.install()
  await hook(p)
  return p
}
async function put(p, color, design) {
  await p.evaluate(() => window.__getApi().dispatch({ type: 'load', designs: [] }))
  await p.evaluate((c) => window.__getApi().setColorId(c), color)
  await p.waitForFunction(() => window.__getApi().studio.designs.length === 0)
  await p.waitForTimeout(1200)
  if (!design) return
  const b64 = readFileSync(EJ + design).toString('base64')
  await p.evaluate(async ({ b64, name }) => {
    const url = 'data:image/png;base64,' + b64; const im = new Image(); im.src = url; await im.decode()
    window.__getApi().addImage({ preview: url, original: url, fileName: name, fileSize: 0, width: im.naturalWidth, height: im.naturalHeight })
  }, { b64, name: design })
  await p.waitForFunction(() => window.__getApi().studio.designs.length > 0, null, { timeout: 15000 })
  await p.waitForTimeout(500)
  await p.evaluate(({ x, y, w }) => { const a = window.__getApi(); const d = a.studio.designs[0]; a.update(d.id, { position: { x, y }, size: { width: w, height: w * a.stageAspect * d.pixelHeight / d.pixelWidth } }) }, { ...POS, y: Y[design], w: W[design] })
  await p.waitForTimeout(500)
  await p.evaluate(() => window.__getApi().dispatch({ type: 'select', id: null }))
}
const shot = async (p, out, wait = 2500) => { await p.waitForTimeout(wait); const b = await stageBox(p); await p.screenshot({ path: OUT + out, clip: { x: b.x, y: b.y, width: b.w, height: b.h } }) }

export default async (page) => {
  const browser = page.context().browser()
  const log = []
  if (ONLY.includes('k')) {
    const p = await open(browser, { deviceScaleFactor: 2, viewport: { width: 1800, height: 2200 }, reducedMotion: 'reduce' })
    for (const [out, color, design] of [
      ['k-blanco.png', 1], ['k-gris.png', 3], ['k-negro.png', 2],
      ['k-blanco-hazlo.png', 1, 'dhazlo-osc.png'], ['k-gris-hazlo.png', 3, 'dhazlo-osc.png'], ['k-negro-hazlo.png', 2, 'dhazlo.png'], ['k-negro-2027.png', 2, 'd2027.png'],
    ]) { await put(p, color, design); await shot(p, out); log.push(out) }
    await put(p, 2, 'dhazlo.png'); await p.waitForTimeout(2500)
    await p.evaluate(() => { const a = window.__getApi(); a.dispatch({ type: 'select', id: a.studio.designs[0].id }) })
    const b = await stageBox(p); for (let k = 0; k < 10; k++) { await p.mouse.move(b.x + 50 + k * 5, b.y + 50); await p.waitForTimeout(20) }
    await shot(p, 'k-negro-hazlo-guias.png', 3000); log.push('guias')
    await p.context().close()
  }
  if (ONLY.includes('g')) {
    // Giro: el balanceo real del editor (sin(t·0.45)·0.3 rad), de un extremo al otro en 120 cuadros.
    const p = await open(browser, { deviceScaleFactor: 2, viewport: { width: 1800, height: 2200 }, clock: true })
    await put(p, 2, 'dhazlo.png')
    await p.waitForTimeout(2000)
    { const now = await p.evaluate(() => Date.now()); await p.clock.pauseAt(now + 3000) }
    // ir al extremo: buscar t con sin(0.45 t) = 1 → avanzar en pasos y medir no es posible; se avanza medio periodo en 120 pasos
    const half = Math.PI / 0.45 * 1000
    for (let i = 0; i < 120; i++) {
      await p.clock.runFor(Math.round(half / 120))
      await p.waitForTimeout(60)
      const b = await stageBox(p)
      await p.screenshot({ path: OUT + 'giro/g' + String(i).padStart(3, '0') + '.png', clip: { x: b.x, y: b.y, width: b.w, height: b.h } })
    }
    log.push('giro')
    await p.context().close()
  }
  if (ONLY.includes('m')) {
    const p = await open(browser, { deviceScaleFactor: 3, viewport: { width: 430, height: 932 }, isMobile: true, hasTouch: true, reducedMotion: 'reduce' })
    await put(p, 2, 'dhazlo.png')
    await p.waitForTimeout(3000)
    await p.screenshot({ path: OUT + 'm-editor-listo.png' })
    log.push('m')
    await p.context().close()
  }
  return log
}
