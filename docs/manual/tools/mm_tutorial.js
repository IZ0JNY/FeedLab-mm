// Step-by-step tutorials of FeedLab mm (122 GHz and 241 GHz): from the guided procedure to the files for the CNC.
//   node mm_tutorial.js <url> <outdir> <labels.json> <case.json>
// case: {band, maker, model, material, feed, wg, steps, build, tol_um, flange, sys_guide_mm, finish, prefix}
const { chromium } = require('playwright');
const fs = require('fs');
const [URL, OUT, LF, CF] = process.argv.slice(2);
const L = JSON.parse(fs.readFileSync(LF, 'utf8'));
const C = JSON.parse(fs.readFileSync(CF, 'utf8'));
const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const rx = (s) => new RegExp(esc(s));
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ acceptDownloads: true, viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1.5 });
  const p = await ctx.newPage();
  const idle = async (extra = 1500) => {
    await p.waitForTimeout(1000);
    for (let i = 0; i < 900; i++) {
      const busy = (await p.locator('[data-testid="stStatusWidget"]').count()) + (await p.locator('[data-stale="true"]').count())
        + (await p.locator('[data-testid="stSpinner"]').count());
      if (!busy) break; await p.waitForTimeout(1000); }
    await p.waitForTimeout(extra);
  };
  const css = async () => p.addStyleTag({ content: '[data-testid="stToolbar"],[data-testid="stDecoration"],[data-testid="stHeader"]{display:none!important} [data-testid="stToast"]{display:none!important}' });
  const scroller = `(() => { const m=document.querySelector('[data-testid="stMain"]')||document.querySelector('section.main'); let e=m; while(e && e.scrollHeight<=e.clientHeight+5) e=e.parentElement; return e||document.scrollingElement; })()`;
  const scrollTo = async (y) => { await p.evaluate(`(${scroller}).scrollTo(0, ${y})`); await p.waitForTimeout(800); };
  const scrollBy = async (y) => { await p.evaluate(`(${scroller}).scrollBy(0, ${y})`); await p.waitForTimeout(800); };
  const P = C.prefix;
  const shot = async (n) => { await p.mouse.move(1430, 895); await p.waitForTimeout(300); await p.screenshot({ path: `${OUT}/${P}${n}.png` }); console.log('shot', n); };
  const safe = async (name, fn) => { try { await fn(); } catch (e) { console.log('skip', name, String(e).slice(0, 300)); } };
  const pick = async (label, opt, typed) => { const c = p.getByRole('combobox', { name: label }).first(); await c.click(); if (typed) { await p.keyboard.type(typed); await p.waitForTimeout(500); } await p.getByRole('option', { name: opt }).first().click(); await idle(); };
  const tab = async (i) => { await p.getByRole('tab', { name: L.tabs[i], exact: true }).first().click(); await idle(3000); await scrollTo(0); };
  const top = async (text, dy = 0) => { await p.getByText(text, { exact: false }).first().evaluate((e) => e.scrollIntoView({ block: 'start' })); await p.waitForTimeout(700); if (dy) await scrollBy(dy); };
  const click = async (name) => { await p.getByRole('button', { name: rx(name) }).first().click(); await idle(); };
  const sub = async (name) => { await p.getByRole('tab', { name: rx(name) }).first().click(); await idle(2000); };
  const radio = async (text) => { await p.locator('label:visible', { hasText: text }).first().click(); await idle(2500); };
  const num = async (label, v) => { const i = p.getByRole('spinbutton', { name: label }).first(); await i.fill(String(v)); await i.press('Enter'); await idle(); };

  await p.goto(URL, { waitUntil: 'networkidle' }); await idle(2500); await css();
  // 1. band, material, waveguide
  await pick(L.band, rx(C.band));
  await pick(L.material, rx(C.material), C.material.slice(0, 6));
  await safe('wg', async () => { await pick(L.wg_round, rx(C.wg)); });
  await shot('01_sidebar');
  // 2. dish
  await pick(L.maker, rx(C.maker), C.maker.slice(0, 5));
  await pick(L.model, rx(C.model), C.model_typed || '');
  await shot('02_dish');
  // 3. ranking and the feed
  await click(L.find);
  await p.waitForSelector(`text=${L.use.replace('➡️ ', '')}`, { timeout: 300000 }); await idle();
  await pick(L.pick, new RegExp('^' + esc(C.feed)), C.feed.slice(0, 6));
  await p.getByRole('combobox', { name: L.pick }).first().evaluate((e) => e.scrollIntoView({ block: 'center' })); await p.waitForTimeout(800);
  await shot('03_ranking');
  await click(L.use); await idle(2000); await scrollTo(0);
  // 4. band locked: try another band
  await safe('lock', async () => { await pick(L.band, rx(C.other_band)); await idle(2000); await scrollTo(0); await shot('04_band_locked'); });
  // 5. feed design
  await tab(1); await shot('05_design');
  // 6. fast simulation + system
  await tab(3); await idle(3000); await shot('06_sim');
  await safe('system', async () => {
    await top(L.system.slice(0, 25), -40);
    if (C.finish) await pick(L.finish, rx(C.finish));
    if (C.sys_guide_mm) await num(L.glen, C.sys_guide_mm);
    await top(L.system.slice(0, 25), -40); await shot('07_system');
    await scrollBy(520); await shot('08_system2');
  });
  // 7. assembly (defaults) and plate with steps
  await tab(6); await idle(4000);
  await safe('scheme', async () => { await p.locator('label:visible', { hasText: L.recommended }).first().click(); await idle(4000); });
  await scrollTo(0); await shot('09_mount');
  await tab(7); await idle(3000);
  await radio(String(C.steps));
  if (C.build) await radio(C.build);
  await idle(3000); await scrollTo(0); await shot('10_plate');
  await safe('steps', async () => { await top(L.windows.slice(0, 20), -40); await idle(2500); await shot('11_plate_windows'); });
  await safe('3d', async () => { await top(L.steps3d.slice(0, 20), -40); await idle(3500); await shot('12_plate_3d'); });
  // 8. openEMS: plate optimised with the feed (set up, not launched)
  await tab(9); await idle(2000); await sub(L.new); await idle(2000);
  await radio(L.joint_mode); await idle(2500); await shot('13_openems_joint');
  await scrollBy(600); await shot('14_openems_joint2');
  // 9. laboratory: mm-wave tolerances
  await tab(2); await idle(3000);
  await safe('mmtol', async () => {
    await top(L.mmtol.slice(0, 25), -40);
    if (C.tol_um) await num(L.tol_um, C.tol_um);
    if (C.flange) await pick(L.flange, rx(C.flange));
    await top(L.mmtol.slice(0, 25), -40); await shot('15_mmtol');
    await click(L.mmtol_go); await idle(4000);
    await top(L.mmtol.slice(0, 25), -40); await scrollBy(420); await shot('16_mmtol_result');
    await scrollBy(600); await shot('17_mmtol_result2');
  });
  // 10. project outputs: feasibility, CNC files, generate
  await tab(10); await idle(2000);
  await safe('mfg', async () => { await p.getByRole('button', { name: L.mfg_btn }).first().click(); await idle(4000); await scrollTo(0); await shot('18_feasibility'); });
  await safe('cnc', async () => {
    for (const k of L.cnc_boxes) { const c = p.locator('label:visible', { hasText: k }).first(); if (!(await c.locator('input').isChecked())) { await c.click(); await idle(800); } }
    await top(L.cnc_group, -120); await shot('19_outputs_cnc');
    await click(L.gen); await idle(8000);
    await top(L.cnc_group, -120); await scrollBy(400); await shot('20_outputs_files');
  });
  await b.close();
})();
