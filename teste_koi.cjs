// Joga o lago da página por cliques e pelo teclado, e confere rolagem lateral, erros, movimento desligado e sem WebGL.
// Uso: node teste_koi.cjs [pasta das fotos] [url]
const { chromium } = require('C:/Claude_projetos/flow-mcp/node_modules/playwright-core'), pasta = process.argv[2], base = process.argv[3] || 'file:///' + __dirname.replace(/\\/g, '/') + '/';
(async () => {
  let ruim = 0; const diz = (ok, t) => { if (!ok) ruim++; console.log(ok ? 'ok  ' : 'RUIM', t); };
  const b = await chromium.launch({ channel: 'chrome', headless: true, args: ['--use-angle=d3d11', '--ignore-gpu-blocklist'] });
  const abre = async (w, h, u, o = {}) => { const p = await (await b.newContext({ viewport: { width: w, height: h }, ...o })).newPage(); p.er = []; p.on('pageerror', e => p.er.push(e.message)); p.on('requestfailed', e => p.er.push('faltou ' + e.url())); if (o.sem) await p.addInitScript(() => { HTMLCanvasElement.prototype.getContext = (g => function (t, ...a) { return /webgl/.test(t) ? null : g.call(this, t, ...a); })(HTMLCanvasElement.prototype.getContext); }); await p.goto(base + u); await p.waitForTimeout(500); return p; };
  const joga = async (w, h, u, teclado) => {
    const p = await abre(w, h, u); await p.evaluate(() => { const q = LagoVivo.prototype.quadro; LagoVivo.prototype.quadro = function (...a) { window.LV = this; return q.apply(this, a); }; });
    await p.evaluate(() => { const e = document.querySelector('.cena.kb'); scrollTo(0, e.getBoundingClientRect().top + scrollY + innerHeight * 6.6); }); await p.waitForFunction(() => window.LV && LV.pronto && LV.jogo, null, { timeout: 15000 }); await p.waitForTimeout(600);
    const lado = await p.evaluate(() => document.documentElement.scrollWidth > innerWidth), t0 = Date.now(); let batidas = 0, foto = false;
    if (teclado) await p.focus('.lago');
    while (Date.now() - t0 < 30000 && await p.evaluate(() => LV.feitos) < 4) {
      const alvo = await p.evaluate(() => { const l = LV.livres().filter(q => q.chega <= 0 && !LV.naFrente(q)); if (!l.length) return null; const q = l[0], r = LV.tela.getBoundingClientRect(); return { x: r.x + q.x, y: r.y + q.y, i: LV.livres().indexOf(q) }; });
      if (alvo && teclado) { for (let k = 0; k < 20 && await p.evaluate(i => LV.foco !== i, alvo.i); k++) await p.keyboard.press('ArrowRight'); await p.keyboard.press('Enter'); } else if (alvo) await p.mouse.click(alvo.x, alvo.y);
      await p.waitForTimeout(260); if (!foto && pasta && await p.evaluate(() => LV.flores.some(f => f.abre > .3 && f.abre < .7))) { foto = true; await p.screenshot({ path: `${pasta}/joga_${w}.png` }); }
    }
    const r = await p.evaluate(() => ({ feitos: LV.feitos, conta: +document.querySelector('.cena.kb .pontos b').textContent, n: LV.peixes.length, fora: LV.livres().some(q => q.chega <= 0 && (q.y < LV.z.y0 - 1 || q.y > LV.z.y1 + 1)) }));
    const ms = await p.evaluate(() => new Promise(ok => { const t = []; let a = performance.now(); const f = n => { t.push(n - a); a = n; t.length < 90 ? requestAnimationFrame(f) : ok(t.sort((x, y) => x - y)[45]); }; requestAnimationFrame(f); }));
    diz(r.feitos >= 4 && r.conta === r.feitos && !r.fora && !lado && !p.er.length, `${u} ${w}x${h}${teclado ? ' teclado' : ''}: ${r.feitos} lótus em ${Math.round((Date.now() - t0) / 1000)} s, ${r.n} carpas, quadro ${ms.toFixed(0)} ms, lateral ${lado} ${p.er.join()}`);
  };
  await Promise.all([joga(1280, 800, 'index.html'), joga(393, 852, 'en/index.html'), joga(768, 1024, 'es/index.html', true),
    (async () => { for (const [n, o] of [['parado', { reducedMotion: 'reduce' }], ['semwebgl', { sem: 1 }]]) { const p = await abre(1280, 800, 'index.html', o); await p.locator('.cena.kb').scrollIntoViewIfNeeded(); await p.waitForTimeout(900); const r = await p.evaluate(() => { const e = document.querySelector('.cena.kb'), n = document.querySelector('.kb .nome'); return { vivo: e.classList.contains('vivo'), alto: e.offsetHeight, nome: getComputedStyle(n).visibility, lado: document.documentElement.scrollWidth > innerWidth }; }); diz(!r.vivo && r.alto < 1000 && r.nome === 'visible' && !r.lado && !p.er.length, `${n}: ${JSON.stringify(r)} ${p.er.join()}`); if (pasta) await p.locator('.cena.kb').screenshot({ path: `${pasta}/${n}.png` }); } })(),
    (async () => { const p = await abre(1280, 800, 'index.html#koi-blast'); await p.waitForTimeout(2500); const v = await p.evaluate(() => { const r = document.querySelector('.kb .nome').getBoundingClientRect(); return r.top < innerHeight && r.bottom > 0 && getComputedStyle(document.querySelector('.kb .nome')).visibility; }); diz(v === 'visible' && !p.er.length, 'link #koi-blast cai no nome do jogo: ' + v); if (pasta) await p.screenshot({ path: pasta + '/link.png' }); await p.setViewportSize({ width: 700, height: 900 }); await p.waitForTimeout(700); diz(!p.er.length && !await p.evaluate(() => document.documentElement.scrollWidth > innerWidth), 'mudar o tamanho da janela'); })()]);
  await b.close(); process.exit(ruim ? 1 : 0);
})();
