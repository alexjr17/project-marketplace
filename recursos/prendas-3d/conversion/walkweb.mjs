// Modo Caminar del personalizador: activa el paso, captura 4 momentos y revisa que cargue el glb del paso.
const D='C:/Users/Kondory/AppData/Local/Temp/claude/46b1ccf63f754805/59712a09-232b-4cc5-b1e4-f6d8fea91b1f/scratchpad/bl/cap';
const TAG=process.env.TAG||'w';
export default async (page) => {
  const errors=[]; page.on('pageerror',e=>errors.push(String(e).slice(0,200))); page.on('console',m=>{if(m.type()==='error')errors.push(m.text().slice(0,200))});
  await page.setViewportSize({ width: 1400, height: 1100 });
  await page.waitForTimeout(10000);
  const btns = await page.evaluate(() => [...document.querySelectorAll('button')].map(b => (b.getAttribute('aria-label')||b.textContent||'').trim()).filter(t=>/camin|paso|anda/i.test(t)));
  const b=page.locator('button:visible').filter({hasText:/caminando|Caminar/i}).or(page.locator('button[aria-label*="aminar"]:visible')).first();
  let clicked=false; if (await b.count()) { await b.click(); clicked=true; }
  await page.waitForTimeout(6000);
  const cv=page.locator('canvas').first(); const bb=await cv.boundingBox();
  for (let i=0;i<4;i++){ await page.screenshot({ path: `${D}/${TAG}-paso${i}.png`, clip: bb }); await page.waitForTimeout(270); }
  const models = await page.evaluate(() => performance.getEntriesByType('resource').map(r => r.name).filter(n => n.includes('/models/')));
  return {btns, clicked, models, errors};
};
