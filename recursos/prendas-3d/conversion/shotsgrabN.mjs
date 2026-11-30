import fs from 'node:fs';
const D = 'C:/Users/Kondory/AppData/Local/Temp/claude/46b1ccf63f754805/59712a09-232b-4cc5-b1e4-f6d8fea91b1f/scratchpad/qa';
const API = 'http://localhost:8000/api';
export default async function run(page) {
  await page.setViewportSize({ width: 1366, height: 900 });
  const bad = []; page.on('response', async (r) => { if (r.url().includes('/api/templates') && r.status() >= 400) bad.push([r.status(), (await r.text()).slice(0, 300)]); });
  const token = fs.readFileSync(`${D}/otra-ia-token.txt`, 'utf8').trim();
  const me = await (await page.request.get(`${API}/auth/me`, { headers: { Authorization: `Bearer ${token}` } })).json();
  await page.goto('http://localhost:5173/', { waitUntil: 'domcontentloaded' });
  await page.evaluate((d) => localStorage.setItem('marketplace_auth', JSON.stringify(d)), { token, user: me.data?.user ?? me.data });
  await page.goto('http://localhost:5173/admin-panel/templates', { waitUntil: 'domcontentloaded' });
  await page.getByText(process.env.NAME, { exact: true }).first().click({ timeout: 30000 });
  await page.waitForTimeout(1500);
  const edit = page.getByRole('button', { name: /Editar/ }).first();
  if (await edit.count()) await edit.click();
  await page.addScriptTag({ content: `(() => {
    const orig = HTMLCanvasElement.prototype.toDataURL;
    HTMLCanvasElement.prototype.toDataURL = function (...a) {
      const r = orig.apply(this, a);
      if (a[0] === 'image/webp' && r.length > 800) { const t = document.createElement('textarea'); t.className = '__shot'; t.hidden = true; t.value = r; document.body.appendChild(t); }
      return r;
    };
  })();` });
  await page.getByRole('radio', { name: 'Zonas de diseño' }).or(page.getByRole('tab', { name: 'Zonas de diseño' })).or(page.getByRole('button', { name: 'Zonas de diseño' })).first().click({ timeout: 20000 });
  await page.waitForFunction(() => document.querySelectorAll('textarea.__shot').length >= 4, null, { timeout: 90000 });
  const shots = await page.evaluate(() => [...document.querySelectorAll('textarea.__shot')].slice(0, 4).map((t) => t.value));
  shots.forEach((s, i) => fs.writeFileSync(`${D}/shots6/${process.env.KEY}-${i}.webp`, Buffer.from(s.split(',')[1], 'base64')));
  return shots.length;
}
