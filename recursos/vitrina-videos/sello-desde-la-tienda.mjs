export default async function run(page) {
  await page.goto('http://localhost:5180/', { waitUntil: 'domcontentloaded' });
  await page.waitForFunction(() => { const v = getComputedStyle(document.documentElement).getPropertyValue('--app-600').trim(); return v && v !== '124 58 237'; }, null, { timeout: 60000 }).catch(() => {}); await page.waitForTimeout(1000);
  return await page.evaluate(async () => {
    const pt = await import('/src/components/home/pro/printTexture.ts');
    const ba = await import('/src/lib/brandAssets.ts');
    const s = (await (await fetch('http://localhost:8010/api/settings/public')).json()).data;
    const g = s.general || {};
    const icon = g.favicon ? await pt.loadImage(ba.brandPng(g.favicon)).catch(() => null) : null;
    const c = pt.cropToContent(await pt.sampleDesign(g.siteName || 'TOCLEX', pt.brandInk(), pt.accentInk(), icon, false, g.slogan || ''));
    return { slogan: g.slogan, ink: pt.brandInk(), name: g.siteName, hasIcon: !!icon, w: c.width, h: c.height, png: c.toDataURL('image/png') };
  });
}
