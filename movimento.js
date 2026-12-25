// © 2026 Bolim Games. Movimento da página inicial. Tudo parte da rolagem e volta com ela: nada prende a roda do mouse.
// data-mov="on" ou "off" é decidido no <head>: escolha salva da pessoa ou, sem ela, o pedido do aparelho.
(() => {
  const $ = (s, e = document) => e.querySelector(s), $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const vivo = document.documentElement.dataset.mov === 'on';
  const lim = (v, a = 0, b = 1) => Math.min(Math.max(v, a), b), mix = (a, b, t) => a + (b - a) * t;
  const suave = t => t * t * (3 - 2 * t), trecho = (v, a, b) => lim((v - a) / (b - a));
  const sorte = n => { const s = Math.sin(n * 127.1 + 11.7) * 43758.5453; return s - Math.floor(s); };

  const bt = $('.mov');
  bt.hidden = false;
  bt.addEventListener('click', () => {
    try { localStorage.setItem('mov', vivo ? 'off' : 'on'); } catch { /* sem armazenamento: vale só o pedido do aparelho */ }
    history.scrollRestoration = 'manual'; location.reload();
  });

  const tela = $('.tabuleiro'), doces = new Doces(tela, $$('.pecas img'), $('.pontos b'), vivo);
  if (!vivo) {
    let antes = performance.now(), roda = false;
    const passo = t => { doces.passo(Math.min((t - antes) / 1000, 0.032)); antes = t; if (roda) requestAnimationFrame(passo); };
    new IntersectionObserver(([e]) => { const era = roda; roda = e.isIntersecting; if (roda && !era) { antes = performance.now(); requestAnimationFrame(passo); } }).observe(tela);
    return;
  }

  const cenas = [];
  const cena = (el, mede, quadro) => { const c = { el, mede, quadro, topo: 0, alto: 0 }; cenas.push(c); return c; };

  // ---------- 1. Abertura: as coisas caem sobre o título e param no fio ----------
  {
    const area = $('.abre'), svg = $('.fio-chao'), fios = $$('path', svg), M = 48;
    let L, A, chao, blocos = [], corpos, u = new Float32Array(M), w = new Float32Array(M), pulo = 3, olhar = null;
    const soma = el => { let x = 0, y = 0; for (let e = el; e && e !== area; e = e.offsetParent) { x += e.offsetLeft; y += e.offsetTop; } return { x, y, w: el.offsetWidth, h: el.offsetHeight }; };
    const mede = () => {
      L = area.clientWidth; A = area.clientHeight; chao = A - 34;
      const c = document.createElement('canvas').getContext('2d');
      blocos = $$('.letra').map(el => {
        const r = soma(el); c.font = getComputedStyle(el).font; const m = c.measureText(el.textContent);
        const base = r.y + (r.h - m.fontBoundingBoxAscent - m.fontBoundingBoxDescent) / 2 + m.fontBoundingBoxAscent;
        return { x: r.x, y: base - m.actualBoundingBoxAscent, w: r.w, h: m.actualBoundingBoxAscent + m.actualBoundingBoxDescent };
      });
      const p = soma($('.abre p')); blocos.push({ x: p.x, y: p.y + 4, w: p.w, h: p.h - 8 });
      svg.setAttribute('viewBox', `0 0 ${L} 80`);
      const usa = $$('.coisa').filter(e => getComputedStyle(e).display !== 'none');
      if (!corpos) corpos = usa.map((el, i) => ({ el, x: L * (0.06 + 0.88 * ((i * 0.618) % 1)), y: -120 - i * 130, vx: (sorte(i) - 0.5) * 260, vy: 0, g: sorte(i + 9) * 6, vg: 0, peso: 1 }));
      for (const b of corpos) { b.r = b.el.offsetWidth * 0.45; b.x = lim(b.x, b.r, L - b.r); b.y = Math.min(b.y, chao - b.r); }
    };
    const toca = (b, nx, ny, fundo) => {
      b.x += nx * fundo; b.y += ny * fundo; const vn = b.vx * nx + b.vy * ny; if (vn >= 0) return 0;
      const q = vn < -140 ? 1.42 : 1; b.vx -= nx * vn * q; b.vy -= ny * vn * q;
      if (ny < -0.5) { b.vx *= 0.985; b.vg = mix(b.vg, b.vx / b.r, 0.25); b.apoio = true; }
      return -vn;
    };
    const passo = h => {
      for (const b of corpos) {
        if (b.preso) continue;
        b.apoio = false; b.vy += 2300 * h; b.x += b.vx * h; b.y += b.vy * h; b.g += b.vg * h;
      }
      for (let i = 0; i < corpos.length; i++) for (let j = i + 1; j < corpos.length; j++) {
        const a = corpos[i], b = corpos[j], dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy) || 1, f = a.r + b.r - d; if (f <= 0) continue;
        const nx = dx / d, ny = dy / d, ma = a.preso ? 0 : b.preso ? 1 : 0.5, mb = 1 - ma, v = (b.vx - a.vx) * nx + (b.vy - a.vy) * ny;
        a.x -= nx * f * ma; a.y -= ny * f * ma; b.x += nx * f * mb; b.y += ny * f * mb;
        if (v < 0) { const k = v * (v < -140 ? 1.35 : 1); a.vx += nx * k * ma; a.vy += ny * k * ma; b.vx -= nx * k * mb; b.vy -= ny * k * mb; if (ny > 0.5) a.apoio = true; if (ny < -0.5) b.apoio = true; }
      }
      for (const b of corpos) {
        if (b.preso) continue;
        for (const q of blocos) {
          const cx = lim(b.x, q.x, q.x + q.w), cy = lim(b.y, q.y, q.y + q.h); let dx = b.x - cx, dy = b.y - cy, d = Math.hypot(dx, dy);
          if (d >= b.r) continue;
          if (!d) { dx = 0; dy = -1; d = 1; b.y = q.y; }
          toca(b, dx / d, dy / d, b.r - (cx === b.x && cy === b.y ? 0 : d));
        }
        if (b.x < b.r) toca(b, 1, 0, b.r - b.x); else if (b.x > L - b.r) toca(b, -1, 0, b.x - L + b.r);
        if (b.y > chao - b.r) { const f = toca(b, 0, -1, b.y - chao + b.r); if (f > 90) w[lim(Math.round(b.x / L * (M - 1)), 1, M - 2)] += f * 0.5; }
        if (b.apoio) { // volta a ficar em pé, como joão-bobo
          const g = Math.atan2(Math.sin(b.g), Math.cos(b.g)); b.vg += (-g * 42 - b.vg * 7) * h; b.vx *= 1 - 2.2 * h;
        }
      }
    };
    const corda = dt => {
      for (let s = 0; s < 2; s++) {
        for (let i = 1; i < M - 1; i++) w[i] += ((u[i - 1] + u[i + 1] - 2 * u[i]) * 900 - u[i] * 60 - w[i] * 5) * dt / 2;
        for (let i = 1; i < M - 1; i++) u[i] = lim(u[i] + w[i] * dt / 2, -26, 26);
      }
      let d = ''; for (let i = 0; i < M; i++) d += `${i ? 'L' : 'M'}${(i / (M - 1) * L).toFixed(1)} ${(46 + u[i]).toFixed(1)}`;
      for (const f of fios) f.setAttribute('d', d);
    };
    const c = cena(area, mede, (y, dt, agora, dy) => {
      if (Math.abs(dy) > 2) for (const b of corpos) if (b.apoio) { b.vy -= Math.min(Math.abs(dy) * 9, 420) * (0.5 + sorte(b.r + agora) * 0.7); b.vx += (sorte(b.x) - 0.5) * 160; }
      if (agora > pulo && y < A * 0.5) { pulo = agora + 1.4; const b = corpos[Math.floor(Math.random() * corpos.length)]; if (b.apoio) { b.vy = -620; b.vx += (Math.random() - 0.5) * 260; b.vg = (Math.random() - 0.5) * 16; } }
      for (let k = 0; k < 4; k++) passo(dt / 4);
      corda(dt);
      for (const b of corpos) { const i = lim(Math.round(b.x / L * (M - 1)), 0, M - 1), a = b.y > chao - b.r - 6 ? u[i] : 0; b.el.style.transform = `translate3d(${(b.x - b.el.offsetWidth / 2).toFixed(1)}px,${(b.y - b.el.offsetHeight / 2 + a).toFixed(1)}px,0) rotate(${b.g.toFixed(3)}rad)`; }
    });
    mede();
    const local = e => { const r = area.getBoundingClientRect(); return [e.clientX - r.x, e.clientY - r.y]; };
    for (const b of corpos) {
      let rastro = [], ox, oy;
      b.el.addEventListener('pointerdown', e => {
        if (e.button || b.preso) return; e.preventDefault(); b.el.setPointerCapture(e.pointerId);
        const [x, y] = local(e); ox = b.x - x; oy = b.y - y; b.preso = true; b.vx = b.vy = b.vg = 0; rastro = [[e.timeStamp, x, y]]; b.el.classList.add('pega');
      });
      b.el.addEventListener('pointermove', e => {
        if (!b.preso) return; const [x, y] = local(e); b.x = lim(x + ox, b.r, L - b.r); b.y = lim(y + oy, b.r, chao - b.r);
        rastro.push([e.timeStamp, x, y]); rastro = rastro.filter(r => e.timeStamp - r[0] < 90);
      });
      const solta = e => {
        if (!b.preso) return; b.preso = false; b.el.classList.remove('pega');
        const p = rastro[0], q = rastro.at(-1), t = Math.max(q[0] - p[0], 8) / 1000;
        if (e.timeStamp - q[0] < 90) { b.vx = lim((q[1] - p[1]) / t, -2600, 2600); b.vy = lim((q[2] - p[2]) / t, -2600, 2600); b.vg = b.vx / b.r; }
      };
      b.el.addEventListener('pointerup', solta); b.el.addEventListener('pointercancel', solta);
    }
    // O mouse passando empurra o que estiver perto.
    area.addEventListener('pointermove', e => {
      if (e.pointerType !== 'mouse' || e.buttons) { olhar = null; return; }
      const [x, y] = local(e), dx = olhar ? x - olhar[0] : 0, dy = olhar ? y - olhar[1] : 0; olhar = [x, y];
      for (const b of corpos) if (Math.hypot(b.x - x, b.y - y) < b.r + 14) { b.vx += lim(dx * 14, -500, 500); b.vy += lim(dy * 14 - 40, -500, 200); }
    });
  }

  // ---------- 2. Cotton Rush: a janela cresce, a câmera desce a trilha e a janela fecha no tabuleiro ----------
  {
    const el = $('.cena.cr'), palco = $('.palco', el), mundo = $('.mundo', el), mapa = $('.mapa', el), tilo = $('.anda', el), [f1, f2] = $$('.frase span', el), placas = $$('.placa', el), vez = $('.vez', el), chuva = $$('.chuva img', el), conta = $('[data-conta]', el), ancora = $('.ancora', el);
    const FIO = JSON.parse(mapa.dataset.fio), PROP = 6400 / 1179, lingua = document.documentElement.lang;
    let L, A, mL, mA, mX, abre, viaja, fecha, alvo, aT, lado = 1, alto;
    const fio = q => { const i = lim(q) * (FIO.length - 1), a = Math.floor(i); return mix(FIO[a], FIO[Math.min(a + 1, FIO.length - 1)], i - a) * mL; };
    const mede = () => {
      L = palco.clientWidth; A = palco.clientHeight; alto = L < 832;
      mL = Math.max(L, A * 0.62); mA = mL * PROP; mX = (L - mL) / 2; mapa.style.width = mL + 'px';
      abre = A * 1.1; viaja = lim((mA - A) / 2.2, A * 1.8, A * 3.4); fecha = A * 0.7;
      el.style.height = abre + viaja + fecha + A * 1.7 + 'px'; ancora.style.top = abre + viaja * 0.14 + 'px';
      const a = tela.getBoundingClientRect(), b = palco.getBoundingClientRect(); alvo = { x: a.x - b.x, y: a.y - b.y, w: a.width, h: a.height }; aT = tilo.offsetHeight;
    };
    cena(el, mede, (y, dt, agora) => {
      const e = suave(trecho(y, 0, abre)), v = trecho(y, abre * 0.86, abre + viaja), f = suave(trecho(y, abre + viaja, abre + viaja + fecha)), nasce = suave(trecho(y, -A * 0.75, -A * 0.1));
      const w0 = Math.min(L, A) * 0.24 * mix(0.2, 1, nasce);
      let w = w0 * (L / w0) ** e, h = w0 * (A / w0) ** e, x = (L - w) / 2, t = (A - h) / 2, r = Math.min(w, h) * 0.24 * (1 - e ** 3);
      if (f) { x = mix(0, alvo.x, f); t = mix(0, alvo.y, f); w = mix(L, alvo.w, f); h = mix(A, alvo.h, f); r = 28 * f; }
      mundo.style.clipPath = e === 1 && !f ? 'none' : `inset(${t.toFixed(1)}px ${(L - x - w).toFixed(1)}px ${(A - t - h).toFixed(1)}px ${x.toFixed(1)}px round ${r.toFixed(1)}px)`;
      palco.style.backgroundColor = e === 1 ? '#ffcfdc' : '#fff';
      // As duas metades da frase são empurradas pela borda da janela.
      const fora = (alto ? h : w) / 2 + 22;
      f1.style.transform = alto ? `translate(-50%,calc(-100% - ${fora}px))` : `translate(calc(-100% - ${fora}px),-50%)`;
      f2.style.transform = alto ? `translate(-50%,${fora}px)` : `translate(${fora}px,-50%)`;
      f1.style.opacity = f2.style.opacity = e === 1 ? 0 : nasce;
      // Câmera presa no Tilo enquanto a janela é pequena; depois mostra o mapa inteiro na largura.
      const cam = v * (mA - A), foco = A * mix(0.5, alto ? 0.62 : 0.56, e), ty = cam + foco, tx = fio(ty / mA), z = mix(Math.min(L, A) * 0.2 / aT, 1, e), sx = mix(L / 2, mX + tx, e), sy = mix(A / 2 + aT * z * 0.44, foco, e);
      mapa.style.transform = `translate3d(${(sx - tx * z).toFixed(1)}px,${(sy - ty * z).toFixed(1)}px,0) scale(${z.toFixed(4)})`;
      const anda = ty / (mL * 0.055), rumo = fio((ty + 30) / mA) - tx; if (Math.abs(rumo) > 1.5) lado += (Math.sign(rumo) - lado) * (1 - Math.exp(-dt * 9));
      const pulo = Math.abs(Math.sin(anda)), respira = Math.sin(agora * 3) * 0.02;
      tilo.style.transform = `translate3d(${tx.toFixed(1)}px,${ty.toFixed(1)}px,0) translate(-50%,-92%) translateY(${(-pulo * 16).toFixed(1)}px) rotate(${(Math.sin(anda) * 6).toFixed(2)}deg) scale(${(lado * (1 - respira + (1 - pulo) * 0.05)).toFixed(3)},${(1 + respira - (1 - pulo) * 0.05).toFixed(3)})`;
      tilo.style.opacity = 1 - f;
      chuva.forEach((d, i) => { const k = +d.dataset.k, q = trecho(v, i * 0.115, i * 0.115 + 0.34 / k); d.style.transform = `translate3d(0,${mix(A * 1.15, -A * 0.45, q).toFixed(1)}px,0) rotate(${(q * 260 * (i % 2 ? 1 : -1)).toFixed(1)}deg)`; d.style.visibility = q > 0 && q < 1 ? 'visible' : 'hidden'; });
      [[0.03, 0.14, 0.42, 0.52], [0.56, 0.66, 0.9, 1]].forEach(([a, b, c, d], i) => {
        const entra = suave(trecho(v, a, b)), sai = suave(trecho(v, c, d)), s = placas[i].style;
        s.opacity = Math.min(entra, 1 - sai); s.visibility = entra && sai < 1 ? 'visible' : 'hidden';
        s.transform = `translateY(${((1 - entra) * 130 - sai * 150).toFixed(1)}px) rotate(${((1 - entra) * 7 - sai * 5).toFixed(2)}deg) scale(${mix(0.86, 1, entra).toFixed(3)})`;
      });
      const n = Math.max(1, Math.round(suave(trecho(v, 0.58, 0.8)) * 1000)).toLocaleString(lingua); if (conta.textContent !== n) conta.textContent = n;
      const g = trecho(f, 0.72, 1);
      tela.style.opacity = g; tela.style.pointerEvents = g > 0.9 ? 'auto' : 'none'; vez.style.opacity = g; vez.style.transform = `translateY(${((1 - suave(g)) * 50).toFixed(1)}px)`;
      doces.visivel = g > 0;
      if (g) doces.passo(dt);
    });
  }

  // ---------- 3. Telas do Cotton Rush: baralho que abre em leque ----------
  {
    const el = $('.leque'), cartas = $$('li', el); let L, A;
    cena(el, () => { L = innerWidth; A = innerHeight; }, y => {
      const q = suave(trecho(y, -A * 0.75, -A * 0.05)), passo = Math.min(L * 0.27, cartas[0].offsetWidth * 1.06);
      cartas.forEach((c, i) => { const k = i - 1; c.style.transform = `translate(calc(-50% + ${(k * passo * q).toFixed(1)}px),${((1 - q) * 160 + Math.abs(k) * 34 * q).toFixed(1)}px) rotate(${(k * mix(2, 9, q)).toFixed(2)}deg) scale(${mix(0.86, 1, q).toFixed(3)})`; });
    });
  }

  // ---------- 4. TidyGO!: rolar arruma a bagunça e descobre o nome do jogo ----------
  {
    const el = $('.cena.tg'), palco = $('.palco', el), itens = $$('.item', el), caixas = $$('.caixa', el), atras = $$('.atras', el), fim = $('.fim', el), logo = $('h2', fim), resto = $$('p', fim), ancora = $('.ancora', el), tela2 = $('.festa', el), g = tela2.getContext('2d'), N = itens.length;
    let L, A, bocas, casas, tam, arruma, papel = [], antes = 0;
    const mede = () => {
      L = palco.clientWidth; A = palco.clientHeight; arruma = A * 2.3;
      el.style.height = A * 0.25 + arruma + A * 1.5 + 'px'; ancora.style.top = A * 0.25 + arruma + A * 0.35 + 'px';
      bocas = caixas.map(c => ({ x: c.offsetLeft + c.offsetParent.offsetLeft + c.offsetWidth / 2, y: c.offsetTop + c.offsetParent.offsetTop + c.offsetHeight * 0.16, h: c.offsetHeight }));
      const y0 = bocas[0].y + bocas[0].h * 0.95, W = Math.min(L, 1280) - 20, H = A - y0 - 8, col = Math.max(3, Math.round(Math.sqrt(N * W / H))), lin = Math.ceil(N / col);
      tam = Math.min(Math.sqrt(W * H / N) * 1.16, 190);
      casas = itens.map((_, i) => { const l = Math.floor(i / col), n = l === lin - 1 ? N - l * col : col; return { x: (L - W) / 2 + (i % col + 0.5 + (sorte(i) - 0.5) * 0.5) * W / n, y: y0 + (l + 0.5 + (sorte(i + 50) - 0.5) * 0.4) * H / lin, g: (sorte(i + 99) - 0.5) * 110 }; });
      itens.forEach(i => { i.style.width = i.style.height = tam + 'px'; });
      const z = Math.min(devicePixelRatio || 1, 2); tela2.width = L * z; tela2.height = A * z; g.setTransform(z, 0, 0, z, 0, 0);
    };
    cena(el, mede, (y, dt, agora) => {
      const cai = trecho(y, -A * 0.85, -A * 0.02), p = trecho(y, A * 0.25, A * 0.25 + arruma), f = suave(trecho(y, A * 0.25 + arruma, A * 0.8 + arruma)), cheio = [0, 0, 0], bate = [0, 0, 0];
      itens.forEach((im, i) => {
        const c = casas[i], b = +im.dataset.c, m = bocas[b], ini = i / N * 0.84, q = trecho(p, ini, ini + 0.16);
        let x, yy, s, r;
        if (q < 0.76) { // voa em arco até a boca da caixa
          const t = suave(q / 0.76), alto = m.y - m.h * 0.4; x = mix(c.x, m.x, t); yy = mix(c.y, alto, t) - Math.sin(t * Math.PI) * A * 0.09; s = mix(1, 0.52, t); r = mix(c.g, 0, t) + Math.sin(t * Math.PI) * 120 * (i % 2 ? 1 : -1);
        } else { const t = (q - 0.76) / 0.24; x = m.x; yy = mix(m.y - m.h * 0.4, m.y + m.h * 0.42, t * t); s = 0.52; r = 0; }
        const k = lim(cai * 1.6 - sorte(i + 7) * 0.6), queda = 1 - (k < 0.72 ? (k / 0.72) ** 2 : 1 - Math.sin((k - 0.72) / 0.28 * Math.PI) * 0.09); yy -= queda * A * 1.1;
        if (q === 0 && k === 1) r += Math.sin(agora * 1.7 + i) * 1.6;
        im.style.transform = `translate3d(${(x - tam / 2).toFixed(1)}px,${(yy - tam / 2).toFixed(1)}px,0) rotate(${r.toFixed(1)}deg) scale(${s.toFixed(3)})`;
        im.style.visibility = q === 1 ? 'hidden' : 'visible'; im.style.zIndex = q > 0 ? 3 : 2;
        if (q > 0.96) cheio[b]++;
        const d = trecho(p, ini + 0.15, ini + 0.185); if (d > 0 && d < 1) bate[b] = Math.max(bate[b], Math.sin(d * Math.PI));
      });
      caixas.forEach((c, i) => {
        const t = `${cheio[i]}/${N / 3}`, o = $('b', c); if (o.textContent !== t) o.textContent = t; c.classList.toggle('cheia', cheio[i] === N / 3);
        const some = lim(f * 1.5 - i * 0.15); atras[i].style.transform = c.style.transform = `translateY(${(-some * some * A * 0.5).toFixed(1)}px) scale(${(1 + bate[i] * 0.07).toFixed(3)},${(1 - bate[i] * 0.09).toFixed(3)})`;
      });
      logo.style.transform = `translateY(${mix(70, 0, f).toFixed(1)}px) scale(${mix(0.88, 1, f).toFixed(3)}) rotate(${(Math.sin(f * Math.PI * 2) * 4 * (1 - f)).toFixed(2)}deg)`;
      resto.forEach((e, i) => { const q = suave(lim(f * 1.7 - 0.5 - i * 0.2)); e.style.opacity = q; e.style.transform = `translateY(${((1 - q) * 40).toFixed(1)}px)`; });
      if (f > 0.25 && antes <= 0.25) for (let i = 0; i < 130; i++) { const a = -Math.PI / 2 + (Math.random() - 0.5) * 2.4, v = 500 + Math.random() * 900; papel.push({ x: L / 2, y: A * 0.62, vx: Math.cos(a) * v, vy: Math.sin(a) * v, g: Math.random() * 6, vg: (Math.random() - 0.5) * 16, t: 0, c: ['#fff', '#00694f', '#b5106b', '#4a1f52', '#ff7a2f'][i % 5], l: 6 + Math.random() * 9 }); }
      antes = f;
      if (papel.length || tela2.sujo) {
        g.clearRect(0, 0, L, A); tela2.sujo = papel.length > 0;
        for (const o of papel) { o.t += dt; o.vx *= 1 - 1.6 * dt; o.vy = o.vy * (1 - 1.6 * dt) + 1100 * dt; o.x += o.vx * dt; o.y += o.vy * dt; o.g += o.vg * dt; g.save(); g.translate(o.x, o.y); g.rotate(o.g); g.scale(1, Math.cos(o.g * 1.7)); g.fillStyle = o.c; g.fillRect(-o.l / 2, -o.l / 3, o.l, o.l / 1.5); g.restore(); }
        papel = papel.filter(o => o.y < A + 30 && o.t < 5);
      }
    });
  }

  // ---------- 5. Telas do TidyGO!: fita que corre com a rolagem e vira como páginas ----------
  {
    const el = $('.fita'), ul = $('ul', el), li = $$('li', ul); let L, A, W, pos, puxa = 0;
    cena(el, () => { L = innerWidth; A = innerHeight; W = ul.scrollWidth; pos = li.map(i => i.offsetLeft + i.offsetWidth / 2); }, (y, dt, _, dy) => {
      const q = trecho(y, -A * 0.9, el.offsetHeight * 0.75), sobra = Math.max(W - L, 0), x = mix(L * 0.22, -sobra - L * 0.12, q);
      puxa += (lim(dy * 0.5, -9, 9) - puxa) * (1 - Math.exp(-dt * 8));
      ul.style.transform = `translate3d(${x.toFixed(1)}px,0,0)`;
      li.forEach((c, i) => { const k = lim((pos[i] + x - L / 2) / (L * 0.6), -1.3, 1.3); c.style.transform = `perspective(900px) translateY(${(Math.abs(k) * 44).toFixed(1)}px) rotateY(${(-k * 26).toFixed(2)}deg) rotateZ(${(k * 3).toFixed(2)}deg) skewX(${(-puxa).toFixed(2)}deg)`; });
    });
  }

  // ---------- 6. Koi Blast!: a roda de carpas dispara e revela o nome; ondas trocam de lago; no fim, um lago para jogar ----------
  {
    const el = $('.cena.kb'), palco = $('.palco', el), tela = $('.lago', el), espera = $('.espera', el), nome = $('.nome', el), partes = [...nome.children], nomes = $$('.passeio b', el), leg = $('.passeio p', el), vez = $('.vez', el), ancora = $('.ancora', el);
    let L, A, indo = false, passou = false, vivo2 = null;
    const troca = [[2.55, 3.25], [3.6, 4.3], [4.65, 5.35]], centro = [[.5, .5], [.18, .7], [.82, .3]];
    try { const l = new LagoVivo(tela, $('.pontos b', el)); if (l.L.gl) { vivo2 = l; el.classList.add('vivo'); } } catch { /* sem WebGL: fica o lago parado */ }
    tela.addEventListener('blur', () => { indo = false; });
    if (vivo2) {
      // A arte pesa: só desce quando a pessoa está chegando perto.
      const para = () => { el.classList.remove('vivo'); vivo2 = null; el.style.height = ''; for (const e of [nome, ...partes]) e.removeAttribute('style'); mede(); };   // a arte não veio: volta o lago parado, com nome e texto
      const olho = new IntersectionObserver(([e]) => { if (!e.isIntersecting) return; olho.disconnect(); const s = document.createElement('script'); s.src = el.dataset.r + 'koi-arte.js'; s.onload = () => vivo2.carrega(KOI_ARTE).catch(para); s.onerror = para; document.head.append(s); }, { rootMargin: '250% 0px' }); olho.observe(el);
      cena(el, () => { if (!vivo2) { el.style.height = ''; return; } L = palco.clientWidth; A = palco.clientHeight; el.style.height = A * 7.9 + 'px'; ancora.style.top = A * 1.75 + 'px'; vivo2.medida(L, A); }, (y, dt, agora, dy) => {
        if (!vivo2) return; const v = y / A, roda = v < .1 ? trecho(v, -.85, .1) : v < 1 ? 1 + trecho(v, .1, 1) : 2 + trecho(v, 1, 1.7) ** 1.7;
        if ((v > 1.02) !== passou) { passou = v > 1.02; if (passou && v < 2) for (const f of [1, .8, .6]) vivo2.L.onda(L / 2, A * .52, f); }
        let de = 0, para = 1, raio = [0, 0, 0]; troca.forEach(([a, b], i) => { const q = trecho(v, a, b); if (q > 0) { de = i; para = i + 1; raio = [centro[i][0] * L, centro[i][1] * A, q ** 1.5 * Math.hypot(L, A) * 1.05 + 1]; } if (q === 1) { de = para = i + 1; raio = [0, 0, 0]; } });
        const jogo = suave(trecho(v, 5.55, 6.05)); vivo2.quadro(dt, { roda, anda: dy, passeio: trecho(v, 2.2, 5.75), de, para, raio, jogo });
        const e = suave(trecho(v, -.15, .15)) * (1 - trecho(v, .94, 1.04)); espera.style.opacity = e; espera.style.transform = `scale(${(mix(.86, 1, e) + trecho(v, .1, .94) * .1 - suave(trecho(v, .86, 1)) * .25).toFixed(3)})`;
        const sai = suave(trecho(v, 2.25, 2.65)); nome.style.visibility = v > 1.05 && sai < 1 ? 'visible' : 'hidden'; nome.style.opacity = Math.min(trecho(v, 1.05, 1.2), 1 - sai); nome.style.transform = `translateY(${(-sai * A * .3).toFixed(1)}px)`;
        partes.forEach((p, i) => { const q = trecho(v, 1.08 + i * .13, 1.45 + i * .13), m = q <= 0 ? 0 : 1 + 2 ** (-8 * q) * Math.sin((q * 7 - .75) * 2.094); p.style.transform = i ? `translateY(${((1 - suave(q)) * 46).toFixed(1)}px)` : `scale(${mix(.3, 1, q === 1 ? 1 : m).toFixed(3)})`; p.style.opacity = i ? suave(q) : 1; });
        nomes.forEach((n, i) => { const a = troca[i][0] + .22, q = suave(trecho(v, a, a + .32)), s = suave(trecho(v, i < 2 ? troca[i + 1][0] - .08 : 5.3, i < 2 ? troca[i + 1][0] + .22 : 5.6)); n.style.visibility = q > 0 && s < 1 ? 'visible' : 'hidden'; n.style.opacity = Math.min(q, 1 - s); n.style.transform = `translateY(calc(-50% + ${((1 - q) * 90 - s * 110).toFixed(1)}px)) scale(${mix(.9, 1, q).toFixed(3)})`; });
        leg.style.opacity = suave(trecho(v, 2.8, 3.1)) * (1 - trecho(v, 5.25, 5.5));
        vez.style.opacity = jogo; vez.style.transform = `translateY(${((1 - jogo) * 50).toFixed(1)}px)`; tela.style.cursor = jogo > .9 ? 'pointer' : ''; if (!indo && jogo < .5 && tela.matches(':focus-visible')) { indo = true; scrollTo({ top: el.getBoundingClientRect().top + scrollY + A * 6.3, behavior: 'instant' }); }   // chegou pelo teclado: leva até a parte de jogar, uma vez
      });
    }
    // Telas do jogo boiando na água
    const agua = $('.telas-kb'), li = $$('li', agua); let H;
    cena(agua, () => { H = innerHeight; }, (y, dt, agora) => { li.forEach((c, i) => { const q = suave(trecho(y, -H * (.95 - i * .07), -H * (.3 - i * .07))), b = agora * .9 + i * 1.7; c.style.transform = `translateY(${((1 - q) * 190 + Math.sin(b) * 9).toFixed(1)}px) rotate(${((1 - q) * (i % 2 ? 9 : -9) + Math.sin(b * .8 + 1) * 1.4).toFixed(2)}deg)`; }); });
  }

  // ---------- 7. Fim do fio: ele se desenha até o e-mail ----------
  {
    const el = $('.ajuda'), fios = $$('.fio-fim .traco', el); let A;
    cena(el, () => { A = innerHeight; }, y => { const q = suave(trecho(y, -A * 0.8, -A * 0.25)); fios.forEach(f => { f.style.strokeDashoffset = 1 - q; }); });
  }

  // ---------- Relógio único ----------
  let lista = [], sy = scrollY, larg = 0, alt = 0, antes = performance.now();
  const mede = () => {
    larg = innerWidth; alt = innerHeight;
    for (const c of cenas) c.mede();
    for (const c of cenas) { c.topo = c.el.getBoundingClientRect().top + scrollY; c.alto = c.el.offsetHeight; }
    lista = cenas;
  };
  mede(); document.fonts?.ready.then(mede);
  // As telas giram fora da vista e o navegador adiaria demais: carrega todas quando o resto terminou.
  addEventListener('load', () => { mede(); for (const i of $$('img[loading]')) i.loading = 'eager'; });
  // No celular a barra do navegador muda a altura a cada rolagem: só refaz a conta quando muda de verdade.
  addEventListener('resize', () => { if (innerWidth !== larg || Math.abs(innerHeight - alt) > 140) mede(); });
  if (location.hash) requestAnimationFrame(() => { $(location.hash)?.scrollIntoView(); sy = scrollY; });
  const quadro = t => {
    const dt = lim((t - antes) / 1000, 0.001, 0.032), alvo = scrollY, era = sy; antes = t;
    // Alisa os degraus da roda do mouse; salto grande (link, tecla End) vai direto.
    sy = Math.abs(alvo - sy) > alt * 2.5 ? alvo : sy + (alvo - sy) * (1 - Math.exp(-dt * 16)); if (Math.abs(alvo - sy) < 0.2) sy = alvo;
    for (const c of lista) if (sy + alt * 1.1 > c.topo && sy < c.topo + c.alto + 40) c.quadro(sy - c.topo, dt, t / 1000, sy - era);
    requestAnimationFrame(quadro);
  };
  requestAnimationFrame(quadro);
})();
