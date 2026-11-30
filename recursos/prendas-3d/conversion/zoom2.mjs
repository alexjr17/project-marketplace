// Primeros planos en el personalizador (diseño nuevo del estudio): lienzo agrandado y recortes.
const D='C:/Users/Kondory/AppData/Local/Temp/claude/46b1ccf63f754805/59712a09-232b-4cc5-b1e4-f6d8fea91b1f/scratchpad/bl/cap';
const TAG=process.env.TAG||'z';
export default async (page) => {
  const errors=[]; page.on('pageerror',e=>errors.push(String(e).slice(0,200))); page.on('console',m=>{if(m.type()==='error')errors.push(m.text().slice(0,200))});
  await page.setViewportSize({ width: 3000, height: 2600 });
  await page.waitForFunction(() => !document.body.innerText.includes('Cargando el modelo 3D'), null, { timeout: 60000 }).catch(()=>{});
  await page.waitForTimeout(6000);
  const tab=async(v)=>{ const l=page.getByRole('tab',{name:v,exact:true}).or(page.getByRole('radio',{name:v,exact:true})).or(page.locator('button:visible').filter({hasText:new RegExp('^'+v+'$')})).first(); if(await l.count()) await l.click(); await page.waitForTimeout(3000); };
  const out={};
  for (const v of (process.env.VIEWS||'Frente').split(',')) {
    await tab(v);
    const bb=await page.locator('canvas').first().boundingBox(); out[v]=bb;
    await page.screenshot({ path: `${D}/${TAG}-${v.replace(' ','')}.png`, clip: bb });
  }
  return {errors,out};
};
