// Saca a PNG cada pieza HTML de jobs.json con su tamaño exacto y revisa las cajas de texto.
// node C:/Users/Kondory/.claude/skills/browser-automation/browser.mjs about:blank --script render.mjs
// (JOBS=ruta opcional, ONLY=regex sobre la salida)
import { readFileSync, writeFileSync } from 'node:fs'
import { pathToFileURL } from 'node:url'

const HERE = 'D:/laragon/www/project-marketplace/recursos/colecciones/no-gravity/campana/piezas-fuente'

export default async (page) => {
  const jobs = JSON.parse(readFileSync(process.env.JOBS || HERE + '/jobs.json', 'utf8'))
  const only = process.env.ONLY ? new RegExp(process.env.ONLY) : null
  const done = [], report = []
  for (const j of jobs) {
    if (only && !only.test(j.out)) continue
    await page.setViewportSize({ width: j.w, height: j.h })
    await page.goto(pathToFileURL(j.html).href, { waitUntil: 'load' })
    await page.waitForFunction(() => document.body.dataset.ready === '1', null, { timeout: 15000 }).catch(() => {})
    await page.evaluate(async () => { await Promise.all([...document.images].map(i => i.decode().catch(() => {}))) })
    const res = await page.evaluate(() => {
      // texto fuera del lienzo, desbordado, encimado con otro texto o con una caja (foto/panel/logo)
      const W = document.documentElement.clientWidth, H = document.documentElement.clientHeight
      const out = [], boxes = []
      const fonts = [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family)
      if (!fonts.includes('Unb') || !fonts.includes('ISerif')) out.push('fuentes:' + fonts.join(','))
      const txt = [...document.querySelectorAll('[data-chk]')]
      const rect = el => {
        const rg = document.createRange(); rg.selectNodeContents(el)
        const r = rg.getBoundingClientRect(), e = el.getBoundingClientRect()
        // ancho real del texto (rango) y alto de la caja de línea (el rango suma el ascendente de la fuente)
        return { l: r.left, t: e.top, r: r.right, b: e.bottom, s: el.textContent.slice(0, 28) }
      }
      txt.forEach(el => {
        const r = rect(el)
        if (r.l < 0 || r.t < 0 || r.r > W || r.b > H) out.push('fuera:' + r.s)
        if (el.scrollWidth > el.clientWidth + 2) out.push('desborda:' + r.s)
        boxes.push(r)
      })
      const solid = [...document.querySelectorAll('[data-box]')].map(el => { const r = el.getBoundingClientRect(); return { l: r.left, t: r.top, r: r.right, b: r.bottom, s: el.className } })
      const hit = (a, b) => a.l < b.r - 1 && b.l < a.r - 1 && a.t < b.b - 1 && b.t < a.b - 1
      for (let i = 0; i < boxes.length; i++) {
        for (let k = i + 1; k < boxes.length; k++) if (hit(boxes[i], boxes[k]) && !(boxes[k].s && boxes[i].s.includes(boxes[k].s))) out.push('encima:' + boxes[i].s + '/' + boxes[k].s)
        for (const s of solid) if (hit(boxes[i], s)) out.push('sobre-caja:' + boxes[i].s + '/' + s.s)
      }
      return out
    })
    await page.screenshot({ path: j.out, type: 'png' })
    if (res.length) report.push(j.out + ' ' + res.join(' | '))
    done.push(j.out.split('/').pop())
  }
  writeFileSync(HERE + '/bbox-report.txt', report.join('\n') || 'sin problemas')
  return { renderizadas: done.length, problemas: report }
}
