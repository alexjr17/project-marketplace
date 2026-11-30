import fs from 'node:fs';
const D = 'C:/Users/Kondory/AppData/Local/Temp/claude/46b1ccf63f754805/59712a09-232b-4cc5-b1e4-f6d8fea91b1f/scratchpad/qa';
const API = 'http://localhost:8000/api';
export default async function run(page) {
  await page.setViewportSize({ width: 1366, height: 1000 });
  const token = fs.readFileSync(`${D}/otra-ia-token.txt`, 'utf8').trim();
  const me = await (await page.request.get(`${API}/auth/me`, { headers: { Authorization: `Bearer ${token}` } })).json();
  await page.goto('http://localhost:5173/', { waitUntil: 'domcontentloaded' });
  await page.evaluate((d) => localStorage.setItem('marketplace_auth', JSON.stringify(d)), { token, user: me.data?.user ?? me.data });
  await page.goto('http://localhost:5173/admin-panel/templates', { waitUntil: 'domcontentloaded' });
  await page.getByText(process.env.NAME, { exact: true }).first().click({ timeout: 30000 });
  await page.waitForTimeout(1500);
  const edit = page.getByRole('button', { name: /Editar/ }).first();
  if (await edit.count()) await edit.click();
  await page.getByRole('radio', { name: 'Zonas de diseño' }).or(page.getByRole('tab', { name: 'Zonas de diseño' })).or(page.getByRole('button', { name: 'Zonas de diseño' })).first().click({ timeout: 20000 });
  await page.waitForTimeout(12000);
  const hasPieces = await page.getByRole('radio', { name: 'Piezas del modelo' }).count();
  await page.getByRole('radio', { name: 'Piezas del modelo' }).click();
  await page.waitForTimeout(800);
  const ok = page.getByRole('button', { name: /Usar|Aceptar|Confirmar|Continuar/ }).last();
  if (await ok.count()) await ok.click();
  await page.waitForTimeout(4000);
  const tag = process.env.TAG;
  await page.screenshot({ path: `${D}/pz-${tag}-front.png` });
  for (const v of ['Espalda', 'Manga der.', 'Manga Derecha', 'Manga izq.', 'Manga Izquierda']) {
    const b = page.getByRole('radio', { name: v, exact: true }).or(page.getByRole('button', { name: v, exact: true })).first();
    if (await b.count()) { await b.click(); await page.waitForTimeout(1500); await page.screenshot({ path: `${D}/pz-${tag}-${v.replace(/[ .]/g, '')}.png` }); }
  }
  return { hasPieces };
}
