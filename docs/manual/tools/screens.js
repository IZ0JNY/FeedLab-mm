// Drives FeedLab for the manual's screenshots. node screens.js <url> <outdir> <labels.json>
const { chromium } = require('playwright');
const fs = require('fs');
const [URL, OUT, LF] = process.argv.slice(2);
const L = JSON.parse(fs.readFileSync(LF, 'utf8'));
const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const rx = (s) => new RegExp(esc(s));
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ acceptDownloads: true, viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1.5 });
  const p = await ctx.newPage();
  const idle = async (extra = 1500) => {
    await p.waitForTimeout(1000);
    for (let i = 0; i < 600; i++) {
      const busy = (await p.locator('[data-testid="stStatusWidget"]').count()) + (await p.locator('[data-stale="true"]').count())
        + (await p.locator('[data-testid="stSpinner"]').count());
      if (!busy) break; await p.waitForTimeout(1000); }
    await p.waitForTimeout(extra);
  };
  const css = async () => p.addStyleTag({ content: '[data-testid="stToolbar"],[data-testid="stDecoration"],[data-testid="stHeader"]{display:none!important} [data-testid="stToast"]{display:none!important}' });
  const scroller = `(() => { const m=document.querySelector('[data-testid="stMain"]')||document.querySelector('section.main'); let e=m; while(e && e.scrollHeight<=e.clientHeight+5) e=e.parentElement; return e||document.scrollingElement; })()`;
  const scrollTo = async (y) => { await p.evaluate(`(${scroller}).scrollTo(0, ${y})`); await p.waitForTimeout(800); };
  const scrollBy = async (y) => { await p.evaluate(`(${scroller}).scrollBy(0, ${y})`); await p.waitForTimeout(800); };
  const shot = async (n) => { await p.mouse.move(2, 2); await p.screenshot({ path: `${OUT}/${n}.png` }); console.log('shot', n); };
  const safe = async (name, fn) => { try { await fn(); } catch (e) { console.log('skip', name, String(e).slice(0, 200)); } };
  const pick = async (label, opt, typed) => { const c = p.getByRole('combobox', { name: label }).first(); await c.click(); if (typed) { await p.keyboard.type(typed); await p.waitForTimeout(500); } await p.getByRole('option', { name: opt }).first().click(); await idle(); };
  const tab = async (i) => { await p.getByRole('tab', { name: L.tabs[i], exact: true }).first().click(); await idle(3000); await scrollTo(0); };
  const into = async (text) => { await p.getByText(text, { exact: false }).first().scrollIntoViewIfNeeded(); await p.waitForTimeout(600); };
  const click = async (name) => { await p.getByRole('button', { name: rx(name) }).first().click(); await idle(); };
  const sub = async (name) => { await p.getByRole('tab', { name: rx(name) }).first().click(); await idle(2000); };

  await p.goto(URL, { waitUntil: 'networkidle' }); await idle(2500); await css();
  await shot('s01_start');
  await pick(L.band, /24\.048/);
  await pick(L.material, rx(L.mat_opt), L.mat_opt.slice(0, 8));
  await safe('matinfo', async () => { await click(L.matinfo); await idle(1500); await shot('s03_materials'); await p.keyboard.press('Escape'); await idle(); });
  await pick(L.maker, /Channel Master/, 'Channel');
  await pick(L.model, /243/, '243');
  await shot('s04_wizard');
  await safe('illum', async () => { const e = p.locator('summary', { hasText: L.illum }).first(); await idle(1500); await e.scrollIntoViewIfNeeded(); await scrollBy(-60); await shot('s05_illumination'); });
  await scrollTo(0);
  await click(L.find);
  await p.waitForSelector(`text=${L.use.replace('➡️ ', '')}`, { timeout: 300000 }); await idle();
  await p.getByRole('combobox', { name: L.pick }).first().scrollIntoViewIfNeeded(); await scrollBy(120); await shot('s06_ranking');
  await pick(L.pick, /Dual-Flare/, 'Dual-Flare');
  await click(L.use); await idle(2000);
  await scrollTo(0); await shot('s02_sidebar');
  await safe('diag', async () => { await click(L.diag); await p.getByRole('dialog').first().waitFor(); await idle(2000); await shot('s40_diagnostics'); await p.keyboard.press('Escape'); await idle(); });

  await tab(1); await shot('s07_design');
  await safe('hover', async () => {        // 1.0.1: the dimension under the mouse lights up in orange on the section
    const shotHere = async (n) => { await p.screenshot({ path: `${OUT}/${n}.png` }); console.log('shot', n); };
    const box = p.locator('[data-testid="stNumberInput"]').filter({ hasText: /·\s*[A-Za-z0-9_]+\s*\((mm|°)\)/ }).nth(2);
    await box.scrollIntoViewIfNeeded(); await scrollTo(0);
    const bb = await box.boundingBox(); await p.mouse.move(bb.x + bb.width / 2, bb.y + 8); await p.waitForTimeout(1200);
    await shotHere('s50_design_hover');
    const pt = await p.evaluate(() => {          // first vertex of the lit (orange) trace, in page pixels
      for (const gd of document.querySelectorAll('.js-plotly-plot')) {
        if (!(gd.data && gd.data.some(t => t.meta && t.meta.fl))) continue;
        const tr = gd.querySelectorAll('.scatterlayer .trace');
        for (let i = 0; i < gd.data.length; i++) {
          if (!(gd.data[i].meta && gd.data[i].meta.fl) || !tr[i] || tr[i].style.opacity !== '1') continue;
          const path = tr[i].querySelector('path'); if (!path) continue;
          const m = path.getAttribute('d').match(/M([-\d.]+),([-\d.]+)/); if (!m) continue;
          const r = path.getBoundingClientRect(), b = path.getBBox();
          return { x: r.left + (+m[1] - b.x), y: r.top + (+m[2] - b.y) };
        } }
      return null; });
    if (pt) { await p.mouse.move(pt.x, pt.y); await p.waitForTimeout(1200); await shotHere('s51_design_hover_plot'); }
  });
  await safe('cnc', async () => { const e = p.locator('summary', { hasText: L.cnc.slice(0, 20) }).first(); await e.click(); await idle(); await e.scrollIntoViewIfNeeded(); await scrollBy(-60); await shot('s08_cnc'); });

  await tab(2); await idle(8000); await shot('s09_lab');
  await scrollBy(820); await shot('s10_lab_result');
  await safe('advice', async () => { await into(L.advice); await shot('s11_lab_advice'); });
  await safe('sens', async () => { const s = p.getByRole('button', { name: rx(L.sens) }).first(); await s.scrollIntoViewIfNeeded(); await s.click(); await idle(4000); await s.scrollIntoViewIfNeeded(); await scrollBy(250); await shot('s12_lab_sens'); });
  await safe('opt', async () => { await into(L.opt); await shot('s13_lab_opt'); });
  await safe('tol', async () => { const t = p.getByRole('button', { name: rx(L.tol) }).first(); await t.scrollIntoViewIfNeeded(); await t.click(); await idle(4000); await p.getByText(L.crit).first().waitFor({ timeout: 300000 }); await idle(1500); await into(L.tolhead); await shot('s14_lab_tol'); await scrollBy(700); await shot('s15_lab_tol2'); });

  await tab(3); await idle(3000); await shot('s16_sim');
  await scrollBy(820); await shot('s17_sim_pattern');
  await scrollBy(820); await shot('s18_sim_eff');
  // 3D views are as tall as the part (up to 820 px): bring the whole chart into the 900 px viewport
  const to3d = async () => { const c = p.locator('[data-testid="stPlotlyChart"]:visible').first(); await c.evaluate(e => e.scrollIntoView({ block: 'start' })); await scrollBy(-70); await p.waitForTimeout(1500); };
  await tab(4); await idle(3000); await to3d(); await shot('s19_lobe3d');
  await tab(5); await idle(4000); await to3d(); await shot('s20_model3d');

  await tab(6); await idle(4000); await shot('s21_mount');
  await safe('mount_plate', async () => { await p.getByText(L.plate_scheme.slice(0, 28), { exact: false }).first().click(); await idle(5000); await scrollTo(0); await shot('s22_mount_plate'); });
  await safe('adv', async () => { const e = p.locator('summary', { hasText: L.adv.slice(0, 12) }).first(); await e.click(); await idle(); await e.scrollIntoViewIfNeeded(); await scrollBy(-60); await shot('s23_mount_adv'); await p.getByRole('tab', { name: L.adv_pf }).first().click(); await idle(); await shot('s24_mount_adv2'); await scrollBy(900); await shot('s25_mount_3d'); });
  const top = async (text, dy = 0) => { await p.getByText(text, { exact: false }).first().evaluate((e) => e.scrollIntoView({ block: 'start' })); await p.waitForTimeout(600); if (dy) await scrollBy(dy); };
  await safe('asm_detail', async () => { await top(L.asm_detail, -20); await idle(3000); await shot('s45_mount_detail');
    await p.getByText(L.asm_below.slice(0, 20), { exact: false }).first().click(); await idle(4000); await top(L.asm_detail, 150); await shot('s46_mount_detail_below');
    await scrollBy(820); await shot('s47_mount_holes'); });

  await tab(7); await idle(3000); await shot('s26_plate');
  await safe('platepdf', async () => { await click(L.platepdf); await idle(4000); await scrollBy(650); await shot('s27_plate_views'); });

  await tab(8); await safe('pdf', async () => { await click(L.pdf); await idle(4000); }); await scrollTo(0); await shot('s28_drawing');
  await safe('scripts', async () => { await into(L.scripts); await shot('s29_scripts'); });

  await tab(9); await idle(2000); await shot('s30_openems');
  await safe('new', async () => { await sub(L.new); await shot('s31_openems_new'); await scrollBy(600); await shot('s32_openems_new2'); });
  await safe('oems_plate', async () => { const c = p.locator('label:visible', { hasText: L.oems_plate }).first(); await c.scrollIntoViewIfNeeded(); await c.click(); await idle(2500); await c.evaluate((e) => e.scrollIntoView({ block: 'center' })); await p.waitForTimeout(600); await shot('s48_openems_plate'); });
  await safe('sm', async () => { await scrollTo(0); await sub(L.sm); await shot('s33_spacemap'); });

  const topq = async (text, dy = 0) => { await p.getByText(text, { exact: false }).first().evaluate((e) => e.scrollIntoView({ block: 'start' })); await p.waitForTimeout(600); if (dy) await scrollBy(dy); };
  await tab(10); await idle(2000);
  await safe('prod_check', async () => { await p.getByRole('button', { name: L.mfg_btn }).first().click(); await idle(3000); await topq(L.prod_check, -20); await idle(2000); await shot('s53_mount_check'); });
  await scrollTo(0); await safe('gen', async () => { await click(L.gen); await p.waitForSelector(`text=${L.dlall.replace('⬇️ ', '')}`, { timeout: 300000 }); await idle(2000); }); await scrollTo(0); await shot('s34_output');
  await safe('outdir', async () => { const b = p.getByRole('button', { name: L.opendir, exact: true }).first(); await b.scrollIntoViewIfNeeded(); await scrollBy(250); await shot('s52_output_folder'); });
  await scrollBy(820); await shot('s35_output2');
  await safe('cmp', async () => {
    await p.locator('[data-testid="stFileUploader"]', { hasText: L.cmp_up }).first().locator('input[type=file]').setInputFiles(L.cmp_files);
    await idle(3000); await into(L.cmp); await scrollBy(660); await shot('s41_compare'); await scrollBy(1050); await shot('s42_compare2'); });

  await tab(11); await idle(2000); await shot('s36_measure');
  await safe('m2', async () => { await sub(L.m2); await shot('s37_measure_pattern'); });
  await safe('m3', async () => { await sub(L.m3); await shot('s38_measure_sun'); });
  await safe('m4', async () => { await scrollTo(0); await sub(L.m4);
    await p.locator('[data-testid="stFileUploader"]', { hasText: L.cut_up.slice(0, 14) }).first().locator('input[type=file]').setInputFiles(L.cut_file);
    await idle(3000); await shot('s43_measure_cst'); await scrollBy(600); await shot('s44_measure_cst2'); });

  await tab(12); await idle(4000); await shot('s54_lnb_ring'); await safe('lnb3d', async () => { await to3d(); await shot('s55_lnb_ring_3d'); });
  await tab(13); await idle(2000); await shot('s39_credits');
  await b.close();
})();
