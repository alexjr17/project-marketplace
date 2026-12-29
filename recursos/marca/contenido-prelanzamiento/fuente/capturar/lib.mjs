// helpers compartidos para capturar el personalizador
export async function openStudio(page, { w = 1400, h = 1700, url = 'http://localhost:5173/personaliza/sueter-basico-personalizable' } = {}) {
  const ctx = await page.context().browser().newContext({ deviceScaleFactor: 2, viewport: { width: w, height: h }, locale: 'es-CO', reducedMotion: 'reduce' })
  const p = await ctx.newPage()
  await p.goto(url, { waitUntil: 'networkidle', timeout: 90000 })
  await p.waitForFunction(() => !!document.querySelector('canvas'), null, { timeout: 90000 })
  await p.waitForTimeout(4000)
  await hook(p)
  return { p, ctx }
}
export async function hook(p) {
  return p.evaluate(() => {
    const el = document.querySelector('canvas')
    const key = Object.keys(el).find(k => k.startsWith('__reactFiber'))
    window.__getApi = () => { let f = el[key], n = 0; while (f && n < 400) { const pr = f.memoizedProps; if (pr && pr.api && pr.api.update) return pr.api; f = f.return; n++ } return null }
    return !!window.__getApi()
  })
}
export async function stageBox(p) {
  return p.evaluate(() => {
    const c = document.querySelector('canvas')
    let el = c; while (el && !(el.className && String(el.className).includes('aspect-square'))) el = el.parentElement
    const r = el.getBoundingClientRect()
    // caja del escenario completo (zoomBox): padre absoluto con width en %
    let z = c; while (z && !(z.style && z.style.width && z.style.width.endsWith('%'))) z = z.parentElement
    const zr = z ? z.getBoundingClientRect() : r
    return { x: r.x, y: r.y, w: r.width, h: r.height, zx: zr.x, zy: zr.y, zw: zr.width, zh: zr.height }
  })
}
