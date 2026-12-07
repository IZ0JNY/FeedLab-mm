// Step-by-step tutorial of the manual (W2IMU 24 GHz, 240 cm dish, solid body down to the plate, M2 screws in
// counterbores, openEMS, results, CNC files).  node tutorial.js <url> <outdir> <labels.json> <phase>
//   phase "design": every step up to the launch of the openEMS simulation (and the launch itself if L.launch)
//   phase "results": the openEMS results and the files for the CNC (after the simulation has finished)
//   phase "jlc": the economical JLCCNC order (standard tolerance, drawing, package for the quote)
const { chromium } = require('playwright');
const fs = require('fs');
const [URL, OUT, LF, PHASE] = process.argv.slice(2);
const L = JSON.parse(fs.readFileSync(LF, 'utf8'));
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
  let quiet = false;
  const shot = async (n) => { if (quiet || (PHASE === 'jlc' && !n.startsWith('j'))) return; await p.mouse.move(2, 2); await p.waitForTimeout(300); await p.screenshot({ path: `${OUT}/${n}.png` }); console.log('shot', n); };
  const safe = async (name, fn) => { try { await fn(); } catch (e) { console.log('skip', name, String(e).slice(0, 300)); } };
  const pick = async (label, opt, typed) => { const c = p.getByRole('combobox', { name: label }).first(); await c.click(); if (typed) { await p.keyboard.type(typed); await p.waitForTimeout(500); } await p.getByRole('option', { name: opt }).first().click(); await idle(); };
  const tab = async (i) => { await p.getByRole('tab', { name: L.tabs[i], exact: true }).first().click(); await idle(3000); await scrollTo(0); };
  const top = async (text, dy = 0) => { await p.getByText(text, { exact: false }).first().evaluate((e) => e.scrollIntoView({ block: 'start' })); await p.waitForTimeout(700); if (dy) await scrollBy(dy); };
  const click = async (name) => { await p.getByRole('button', { name: rx(name) }).first().click(); await idle(); };
  const sub = async (name) => { await p.getByRole('tab', { name: rx(name) }).first().click(); await idle(2000); };
  const radio = async (text) => { await p.locator('label:visible', { hasText: text }).first().click(); await idle(2500); };
  const to3d = async () => { const c = p.locator('[data-testid="stPlotlyChart"]:visible').first(); await c.evaluate(e => e.scrollIntoView({ block: 'start' })); await scrollBy(-70); await p.waitForTimeout(2500); };

  await p.goto(URL, { waitUntil: 'networkidle' }); await idle(2500); await css();
  // 1. sidebar: band, material, dish
  await pick(L.band, /24\.048/); await shot('t01_band');
  await pick(L.material, rx(L.mat_opt), L.mat_opt.slice(0, 8)); await shot('t01b_material');
  await pick(L.maker, /Channel Master/, 'Channel');
  await pick(L.model, /243/, '243'); await shot('t02_dish');
  await safe('illum', async () => { await top(L.illum, -60); await idle(1500); await shot('t03_illumination'); });
  await scrollTo(0);
  // 2. the W2IMU from the ranking of the guided procedure
  await click(L.find);
  await p.waitForSelector(`text=${L.use.replace('➡️ ', '')}`, { timeout: 300000 }); await idle();
  await pick(L.pick, new RegExp('^' + esc(L.w2imu)), 'W2IMU');
  await p.getByRole('combobox', { name: L.pick }).first().evaluate((e) => e.scrollIntoView({ block: 'center' })); await p.waitForTimeout(800);
  await shot('t04_ranking');
  await click(L.use); await idle(2000); await scrollTo(0); await shot('t05_sidebar');
  // 3. feed design, CNC option 1: solid body down to the plate
  // the results phase repeats the CNC option and the screws quietly (the files for the CNC must have them)
  quiet = PHASE !== 'design';
  {
    await tab(1); await shot('t06_design');
    const e = p.locator('summary', { hasText: L.cnc.slice(0, 20) }).first(); await e.click(); await idle();
    await top(L.cnc.slice(0, 20), -40); await shot('t07_cnc');
    { const im = p.locator('[class*="st-key-cnc_pick_cone1"] img').first(); await im.scrollIntoViewIfNeeded();
      const bb = await im.boundingBox(); await p.mouse.click(bb.x + bb.width / 2, bb.y + bb.height / 2); await idle(3000); }
    await top(L.cnc.slice(0, 20), -40); await shot('t08_cnc_option1');
    await safe('base', async () => { await top(L.dims, -20); await shot('t09_base_merged'); });
    // 4. fast simulation, 3D pattern, 3D model
    if (!quiet) {
    await tab(3); await idle(3000); await shot('t10_sim');
    await scrollBy(820); await shot('t11_sim_pattern');
    await scrollBy(820); await shot('t12_sim_eff');
    await tab(4); await idle(3000); await to3d(); await shot('t13_lobe3d');
    await tab(5); await idle(4000); await to3d(); await shot('t14_model3d');
    }
    // 5. assembly: metric screws, plate screwed to the base, M2 plate screws in counterbores
    await tab(6); await idle(4000);
    await radio(L.metric);
    await radio(L.plate_scheme.slice(0, 28)); await scrollTo(0); await shot('t15_mount_scheme');
    const adv = p.locator('summary', { hasText: L.adv.slice(0, 12) }).first(); await adv.click(); await idle();
    await top(L.adv.slice(0, 12), -40); await shot('t16_mount_adv_holes');
    await sub(L.adv_gp); await top(L.adv.slice(0, 12), -40); await shot('t17_mount_guide_screws');
    await sub(L.adv_pf); await idle();
    await safe('ps_check', async () => { const c = p.locator('label:visible', { hasText: L.ps_check }).first(); if (!(await c.locator('input').isChecked())) { await c.click(); await idle(); } });
    await pick(L.ps_sel, /^M2$|2-56/);
    await radio(L.head_allen);
    await top(L.adv.slice(0, 12), -40); await shot('t18_mount_m2');
    if (!quiet) {
    await sub(L.adv_pl); await top(L.adv.slice(0, 12), -40); await shot('t19_mount_plate_size');
    await safe('advice', async () => { await top(L.advice_hdr, -60); await shot('t20_mount_screws'); });
    await safe('mount3d', async () => { await top(L.plate3d, -20); await idle(2500); await shot('t21_mount_3d'); });
    await safe('detail', async () => { await top(L.asm_detail, -20); await idle(3000); await shot('t22_mount_detail');
      await p.getByText(L.asm_below.slice(0, 20), { exact: false }).first().click(); await idle(4000);
      await top(L.asm_detail, 150); await shot('t23_mount_detail_below'); await scrollBy(820); await shot('t24_mount_holes'); });
    // 6. WR plate and drawing
    await tab(7); await idle(3000); await shot('t25_plate');
    await tab(8); await safe('pdf', async () => { await click(L.pdf); await idle(4000); }); await scrollTo(0); await shot('t26_drawing');
    // 7. openEMS: installed, new analysis at 100 cells/λ, launch
    await tab(9); await idle(2000); await shot('t27_openems_install');
    await sub(L.new); await idle(2000);
    await safe('sym', async () => { await pick(L.sym, rx(L.sym_q)); });
    await safe('bw', async () => {                 // band ±5 % (Ivan 2026-12-05: the phase-centre note stays away)
      let t = p.getByRole('slider', { name: L.bw }).first();
      if (!(await t.count())) t = p.locator('[role="slider"]:visible').first();   // the first slider of the tab
      await t.focus(); for (let i = 0; i < 5; i++) { await p.keyboard.press('ArrowLeft'); await p.waitForTimeout(150); }
      await t.evaluate((e) => e.blur());
      await idle(); });
    await shot('t28_openems_new'); await scrollBy(600); await shot('t29_openems_new2');
    if (L.launch) {
      await click(L.go); await idle(3000); await shot('t30_openems_started');
      await scrollTo(0); await sub(L.runs); await idle(3000); await shot('t31_openems_running');
    }
    }
  }
  quiet = false;
  if (PHASE === 'jlc') {
    // 10. economical JLCCNC order: standard tolerance ISO 2768-m (±0.2 mm), drawing, package, online workshops
    await tab(2); await idle(3000);
    const lt = p.getByRole('spinbutton', { name: rx(L.lab_tol) }).first();
    await lt.fill('0.200'); await lt.press('Enter'); await idle();
    await click(L.tol_go); await idle(4000);
    await top(L.tol_hdr, -20); await shot('j01_tolerance');
    await scrollBy(700); await shot('j02_tolerance2');
    await tab(8); await idle(3000);
    const dt = p.getByRole('spinbutton', { name: rx(L.draw_tol) }).first();
    await dt.fill('0.200'); await dt.press('Enter'); await idle();
    const mt = p.getByRole('textbox', { name: L.mat_field, exact: true }).first();   // in English: the workshop reads it
    await mt.fill('Aluminium 6061-T6, as machined, smooth, deburred, no anodizing'); await mt.press('Enter'); await idle();
    await safe('pdf', async () => { await click(L.pdf); await idle(4000); });
    await scrollTo(0); await shot('j03_drawing_tol');
    await tab(10); await idle(2000);
    await click(L.pack); await p.waitForSelector(`text=${L.pack_dl.replace('⬇️ ', '')}`, { timeout: 600000 }); await idle(2000);
    await safe('zip', async () => {
      const [dl] = await Promise.all([p.waitForEvent('download'), p.getByRole('button', { name: rx(L.pack_dl.replace('⬇️ ', '')) }).first().click()]);
      await dl.saveAs(`${OUT}/package.zip`); });
    await safe('shops', async () => { await p.locator('summary', { hasText: L.shops.slice(2, 30) }).first().click(); await idle(); });
    await top(L.cost, -40); await shot('j04_package');
    await top(L.shops.slice(2, 30), -60); await shot('j05_workshops');
  }
  if (PHASE === 'results') {
    // 8. openEMS results (simulation done)
    await tab(9); await idle(2000); await sub(L.runs); await idle(3000); await shot('t32_openems_done');
    await sub(L.res); await idle(6000); await shot('t33_openems_results');
    await scrollBy(820); await shot('t34_openems_results2');
    await scrollBy(820); await shot('t35_openems_results3');
    // 9. project outputs: feasibility, files for the CNC, price estimate, package for the quote
    await tab(10); await idle(2000);
    await p.getByRole('button', { name: L.mfg_btn }).first().click(); await idle(4000);
    await top(L.prod_check, -40); await shot('t36_feasibility');
    await safe('feas2', async () => { await scrollBy(700); await shot('t37_feasibility2'); });
    await safe('all', async () => { await p.locator('label:visible', { hasText: L.sel_all }).first().click(); await idle(2000); });
    await top(L.sel_all, -120); await shot('t38_outputs_select');
    await click(L.gen); await p.waitForSelector(`text=${L.dlall.replace('⬇️ ', '')}`, { timeout: 900000 }); await idle(3000);
    await top(L.dlall.replace('⬇️ ', ''), -300); await shot('t39_outputs_files');
    await safe('cost', async () => { await top(L.cost, -40); await shot('t40_cost'); });
    await safe('pack', async () => { await click(L.pack); await idle(6000); await top(L.cost, 300); await shot('t41_package'); });
  }
  await b.close();
})();
