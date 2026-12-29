// Saca a PNG cada pieza HTML de jobs.json (contenido de marca antes del lanzamiento).
// node browser.mjs about:blank --script render.mjs   (JOBS=ruta opcional)
import { readFileSync } from 'node:fs'
import { pathToFileURL } from 'node:url'

export default async (page) => {
  const jobsPath = process.env.JOBS || 'D:/laragon/www/project-marketplace/recursos/marca/contenido-prelanzamiento/fuente/jobs.json'
  const jobs = JSON.parse(readFileSync(jobsPath, 'utf8'))
  const only = process.env.ONLY ? new RegExp(process.env.ONLY) : null
  const done = []
  for (const j of jobs) {
    if (only && !only.test(j.out)) continue
    await page.setViewportSize({ width: j.w, height: j.h })
    await page.goto(pathToFileURL(j.html).href, { waitUntil: 'load' })
    await page.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.decode().catch(() => {}))) })
    const warn = await page.evaluate(() => {
      // texto que se sale de su caja o del lienzo
      const out = []
      const W = document.documentElement.clientWidth, H = document.documentElement.clientHeight
      document.querySelectorAll('[data-chk]').forEach(el => {
        const r = el.getBoundingClientRect()
        if (r.left < 0 || r.top < 0 || r.right > W || r.bottom > H) out.push('fuera:' + el.textContent.slice(0, 30))
        if (el.scrollWidth > el.clientWidth + 2) out.push('desborda:' + el.textContent.slice(0, 30))
      })
      return out
    })
    await page.screenshot({ path: j.out, type: 'png', omitBackground: !!j.transparent })
    done.push(warn.length ? j.out + ' ' + warn.join(' | ') : j.out.split('/').pop())
  }
  return done
}
