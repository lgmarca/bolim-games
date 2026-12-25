// © 2026 Bolim Games. Koi Blast! na página: roda que dispara, passeio pelos lagos e um lago para jogar.
// Quem desenha é o lago do próprio jogo (koi-lago.js). As duas primeiras partes dependem só da rolagem; o lago de jogar tem relógio.
class LagoVivo {
  constructor(tela, conta) {
    this.tela = tela; this.conta = conta; this.L = new Lago(tela); this.t = 0; this.feitos = 0; this.foco = -1; this.pronto = false;
    tela.addEventListener('click', e => { const r = tela.getBoundingClientRect(); this.toque(e.clientX - r.x, e.clientY - r.y); });
    tela.addEventListener('keydown', e => {
      const P = this.livres(); if (!this.jogo || !P.length) return;
      if (e.key.startsWith('Arrow')) { e.preventDefault(); this.foco = (this.foco + (e.key === 'ArrowLeft' || e.key === 'ArrowUp' ? -1 : 1) + P.length) % P.length; }
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); if (this.foco < 0) this.foco = 0; else { this.dispara(P[Math.min(this.foco, P.length - 1)]); this.foco = Math.min(this.foco, this.livres().length - 1); } }
    });
    tela.addEventListener('blur', () => { this.foco = -1; });
  }
  async carrega(arte) {
    const abre = u => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = u; });
    const [a, ...f] = await Promise.all([arte.atlas, ...arte.fundos].map(abre)); this.L.poeAtlas(a, arte.mapa); this.L.fundos(f); this.pronto = true;
  }
  carpa(k, len) { return { k, len, larg: len * .5, fase: Math.random() * 6, amp: .8, s: 0, cam: null }; }

  // ---------- medidas ----------
  medida(w, h) {
    this.w = w; this.h = h; this.estreita = w < 832; this.L.medida(w, h, Math.min(devicePixelRatio || 1, w * h > 1e6 ? 1.5 : 2));
    const m = Math.min(w, h), X = w / 2, Y = h * .52; this.X = X; this.Y = Y; const caminho = pts => Lago.caminho(pts, 0);
    // Roda: entra em espiral, dá a volta e sai disparada para fora
    const R = this.estreita ? [w * .34, w * .5] : [m * .33, m * .47], fora = Math.hypot(w, h) * .62; this.R = R;
    this.roda = [...Array(this.estreita ? 15 : 20)].map((_, i, T) => {
      const den = this.estreita ? 6 : 8, d = i < den ? 0 : 1, n = d ? T.length - den : den, a0 = (d ? i - den : i) / n * 6.283 + d * .3, p = this.carpa(i % 8, (this.estreita ? w * .19 : m * .17) * (d ? 1.08 : .92)), pts = [], por = (r, a) => pts.push([X + Math.cos(a) * r, Y + Math.sin(a) * r]);
      for (let j = 0; j <= 40; j++) { const q = j / 40; por(R[d] + (fora - R[d]) * (1 - q) ** 2, a0 - 2.6 * (1 - q)); }
      const c1 = pts.length; for (let j = 1; j <= 44; j++) por(R[d], a0 + j / 44 * 2.4);
      const c2 = pts.length; for (let j = 1; j <= 34; j++) { const q = j / 34; por(R[d] + (fora * 1.35 - R[d]) * q ** 1.5, a0 + 2.4 + .75 * Math.sqrt(q)); }
      p.cam = caminho(pts); const em = i => p.cam.L[Math.min(i, p.cam.L.length - 1)][2]; p.marcas = [0, em(c1), em(c2 - 1), p.cam.total + p.len * 1.2]; p.base = p.cam.L.map(q => [q[0] - X, q[1] - Y]); return p;
    });
    // Cardume do passeio: três travessias, uma por lago
    this.cardume = [...Array(this.estreita ? 9 : 14)].map((_, i) => {
      const p = this.carpa((i * 3 + 1) % 8, (this.estreita ? w * .21 : m * .19) * (.85 + (i * 37 % 5) * .07)), y = ((i * .618) % 1 - .5) * h * .62, pts = [];
      [[-.25, 1.25, .66], [1.25, -.25, .42], [-.25, 1.25, .56]].forEach(([a, b, c]) => { for (let j = 0; j <= 30; j++) { const q = j / 30; pts.push([(a + (b - a) * q) * w, c * h + y + Math.sin(q * 6 + i * 1.7) * h * .05]); } });
      p.cam = caminho(pts); p.atraso = ((i * .381) % 1); return p;
    });
    // Lago de jogar
    const f = this.estreita ? { x0: 16, x1: w - 16, y0: h * .5, y1: h - 84, fy: h * .4, r: Math.min(w * .13, h * .07) } : { x0: Math.max(w * .4, w / 2 - 190), x1: Math.min(w - 40, w / 2 + 640), y0: h * .42, y1: h - 40, fy: h * .25, r: Math.min(h * .105, 92) };
    this.z = f; f.flor = [0, 1, 2].map(i => [f.x0 + (f.x1 - f.x0) * (i + .5) / 3, f.fy]); this.tamJogo = this.estreita ? Math.min(w * .19, 88) : Math.min(h * .15, 122);
    if (this.peixes) for (const p of this.peixes) { p.len = this.tamJogo; p.larg = p.len * .5; if (p.modo !== 'nada') this.recomeca = true; }
    if (!this.peixes || this.recomeca) this.enche();
  }

  // ---------- jogo ----------
  enche() {
    this.recomeca = false; this.familias = [0, 2, 4]; this.proxima = 6; this.flores = [0, 1, 2].map(a => ({ k: this.familias[a], tem: 0, abre: -1, nasce: 1 })); this.peixes = [];
    for (let i = 0; i < 9; i++) this.poe(this.familias[i % 3], false, [0, 4, 8, 5, 6, 1, 7, 2, 3][i]);
  }
  poe(k, defora, casa) {
    const f = this.z, p = this.carpa(k, this.tamJogo), usadas = this.peixes.map(q => q.casa); p.casa = casa ?? [...Array(9).keys()].find(c => !usadas.includes(c)) ?? 0; const l = Math.floor(p.casa / 3);
    p.y = f.y0 + (f.y1 - f.y0) * (l + .5) / 3; p.x = defora ? this.w + p.len : f.x0 + (f.x1 - f.x0) * (p.casa % 3 + .5) / 3; p.a = defora ? Math.PI : Math.random() * 6.28; p.v = defora ? 170 : 34; p.ate = 0; p.giro = 0; p.modo = 'nada'; p.chega = defora ? 1.6 : 0; p.susto = 0;
    p.pts = [...Array(46)].map((_, j) => [p.x - Math.cos(p.a) * j * 4, p.y - Math.sin(p.a) * j * 4]); this.peixes.push(p);
  }
  livres() { return this.peixes.filter(p => p.modo === 'nada'); }
  toque(x, y) {
    if (!this.jogo) return; this.L.onda(x, y, .8); let bom = null, md = Math.max(44, this.tamJogo * .55);
    for (const p of this.livres()) { const m = p.pts[Math.min(p.pts.length - 1, Math.round(p.len / 8))], d = Math.min(Math.hypot(p.x - x, p.y - y), Math.hypot(m[0] - x, m[1] - y)); if (d < md) { md = d; bom = p; } } if (bom) this.dispara(bom);
  }
  /** Alguém na frente? Olha uma faixa da largura do corpo, na direção em que a carpa está virada. */
  naFrente(p) {
    const c = Math.cos(p.a), s = Math.sin(p.a), alcance = this.tamJogo * 2.2;
    return this.peixes.find(q => q !== p && q.modo === 'nada' && [0, 6, 12, 18].some(i => { const o = q.pts[Math.min(i, q.pts.length - 1)], dx = o[0] - p.x, dy = o[1] - p.y, f = dx * c + dy * s; return f > 4 && f < alcance && Math.abs(dy * c - dx * s) < p.larg * .42; }));
  }
  dispara(p) {
    const a = this.flores.findIndex(f => f.k === p.k && f.abre < 0); if (a < 0) return; const q = this.naFrente(p);
    if (q) { p.susto = q.susto = .5; p.v = -70; this.L.onda(p.x + Math.cos(p.a) * 20, p.y + Math.sin(p.a) * 20, .7); this.L.solta('bolha', p.x, p.y, 7, { v: 70, tam: 11 }); return; }
    const f = this.flores[a], [fx, fy] = this.z.flor[a], r = this.z.r * .42, ang = f.tem * 2.094 + 1.2, d = this.tamJogo * 1.1, c = Math.cos(p.a), s = Math.sin(p.a), tras = p.pts.slice(0, Math.ceil(p.len / 4) + 2).reverse(), ini = [p.x, p.y];
    const P1 = [p.x + c * d, p.y + s * d], ex = fx + Math.cos(ang) * r, ey = fy + Math.sin(ang) * r, P2 = [ex - Math.sin(ang) * d * -.9, ey + Math.cos(ang) * d * .9], curva = [];
    for (let j = 0; j <= 30; j++) { const t = j / 30, m = 1 - t; curva.push([m ** 3 * ini[0] + 3 * m * m * t * P1[0] + 3 * m * t * t * P2[0] + t ** 3 * ex, m ** 3 * ini[1] + 3 * m * m * t * P1[1] + 3 * m * t * t * P2[1] + t ** 3 * ey]); }
    p.cam = Lago.caminho([...tras, ...curva], 0); p.cam.roda = { x: fx, y: fy, r, a0: ang }; p.s = tras.slice(1).reduce((n, o, i) => n + Math.hypot(o[0] - tras[i][0], o[1] - tras[i][1]), 0); p.modo = 'vai'; p.flor = a; p.vs = 160; f.tem++; p.cheio = p.len; this.L.onda(p.x, p.y, 1); this.L.solta('bolha', p.x, p.y, 8, { v: 90, tam: 12 });
  }
  passoJogo(dt) {
    const f = this.z, F = this.peixes;
    for (const p of F) {
      p.susto = Math.max(0, p.susto - dt);
      if (p.modo === 'nada') {
        p.ate -= dt; p.chega -= dt; if (!p.alvo || p.ate < 0 || Math.hypot(p.alvo[0] - p.x, p.alvo[1] - p.y) < p.len * .3) {
          const q = F[Math.floor(Math.random() * F.length)]; if (q.modo === 'nada' && Math.random() < .12) [p.casa, q.casa] = [q.casa, p.casa]; const l = Math.floor(p.casa / 3);
          p.alvo = [f.x0 + (f.x1 - f.x0) * (p.casa % 3 + .5 + (Math.random() - .5) * 1.1) / 3, f.y0 + (f.y1 - f.y0) * (l + .5 + (Math.random() - .5) * 1.1) / 3]; p.ate = 3 + Math.random() * 4;
        }
        let quer = Math.atan2(p.alvo[1] - p.y, p.alvo[0] - p.x), vel = p.chega > 0 ? 170 : 36;
        for (const q of F) if (q !== p && q.modo === 'nada') for (const n of [0, 9, 18]) { const o = q.pts[Math.min(n, q.pts.length - 1)], dx = o[0] - p.x, dy = o[1] - p.y, d = Math.hypot(dx, dy), al = p.len * .75; if (d > al || dx * Math.cos(p.a) + dy * Math.sin(p.a) < 0) continue; quer += (dy * Math.cos(p.a) - dx * Math.sin(p.a) > 0 ? -1.1 : 1.1) * (1 - d / al); }
        const df = Math.atan2(Math.sin(quer - p.a), Math.cos(quer - p.a)); p.v += (vel - p.v) * Math.min(1, dt * 3);
        if (p.v > 0) { p.a += Math.max(-1, Math.min(1, df * 2)) * dt * p.v / (p.len * .46); p.x += Math.cos(p.a) * p.v * dt; p.y += Math.sin(p.a) * p.v * dt; if (p.chega <= 0) { p.x = Math.max(f.x0, Math.min(f.x1, p.x)); p.y = Math.max(f.y0, Math.min(f.y1, p.y)); } }
        const u = p.pts[0]; if (Math.hypot(u[0] - p.x, u[1] - p.y) > 4) { p.pts.unshift([p.x, p.y]); p.pts.length = Math.min(p.pts.length, 46); }
        p.fase += dt * (2 + Math.abs(p.v) * .07); p.amp = .65 + Math.abs(p.v) / 260;
      } else {
        const na = p.s >= p.cam.total; p.vs += ((na ? 46 : 900) - p.vs) * Math.min(1, dt * (na ? 6 : 4)); p.s += p.vs * dt; p.fase += dt * (4 + p.vs * .02); p.amp = na ? .7 : 1.5;
        const falta = lim01((p.s - p.cam.total + p.cheio * 1.6) / (p.cheio * 1.6)); p.len = p.cheio + (f.r * .92 - p.cheio) * falta; p.larg = p.len * .5;
        if (na && !p.chegou) { p.chegou = true; const [x, y] = f.flor[p.flor]; this.L.onda(x, y, .7); this.L.solta('bolha', x, y, 5, { v: 60, tam: 10 }); }
      }
    }
    this.flores.forEach((q, a) => {
      q.nasce = Math.min(1, q.nasce + dt * 2.2); const dela = F.filter(p => p.modo === 'vai' && p.flor === a), [x, y] = f.flor[a];
      if (q.abre < 0 && dela.length === 3 && dela.every(p => p.chegou && p.s > p.cam.total + f.r * .6)) { q.abre = 0; const c = COR[q.k].map(v => v + (1 - v) * .35); this.L.onda(x, y, 1.3); this.L.solta('petala', x, y, 20, { v: 210, tam: 18, dur: 1.2, c: [...c, 1] }); this.L.solta('brilho', x, y, 10, { v: 140, tam: 22 }); this.feitos++; this.conta.textContent = this.feitos; }
      if (q.abre >= 0) { q.abre += dt / 1.7; if (q.abre >= 1) { this.peixes = this.peixes.filter(p => !dela.includes(p)); const usadas = this.flores.map(o => o.k); do { this.proxima = (this.proxima + 1) % 8; } while (usadas.includes(this.proxima)); Object.assign(q, { k: this.proxima, tem: 0, abre: -1, nasce: 0 }); for (let i = 0; i < 3; i++) this.poe(q.k, true); } }
    });
  }
  desenhaJogo(al) {
    const L = this.L, f = this.z, B = [1, 1, 1, al], cam = p => { const P = [[p.x, p.y], ...p.pts].reverse(), l = []; let s = 0; P.forEach((q, i) => { if (i) s += Math.hypot(q[0] - P[i - 1][0], q[1] - P[i - 1][1]); l.push([q[0], q[1], s]); }); p.cam = { L: l, total: s }; p.s = s; };
    this.flores.forEach((q, a) => { const [x, y] = f.flor[a], c = COR[q.k], e = (.8 + .2 * mola(q.nasce)); L.figura('sombra', x, y + 8, f.r * 2.6, 0, [0, 0, 0, .4 * al], 0); L.figura('bacia', x, y, f.r * 2.16 * e, 0, B, 0); L.figura('disco', x, y, f.r * 1.52 * e, 0, [...c, .8 * al * q.nasce], 1);
      for (let i = q.tem; i < 3; i++) { const g = i * 2.094 + 1.2, p = { k: q.k, len: f.r * .86, larg: f.r * .43, fase: 0, amp: 0, s: f.r, cam: { L: [[x + Math.cos(g) * f.r * .45 + Math.sin(g) * f.r * .4, y + Math.sin(g) * f.r * .45 - Math.cos(g) * f.r * .4, 0], [x + Math.cos(g) * f.r * .45 - Math.sin(g) * f.r * .4, y + Math.sin(g) * f.r * .45 + Math.cos(g) * f.r * .4, f.r * .8]], total: f.r * .8 } }; p.s = f.r * .8; L.carpa(p, [0, .06, .12, .2 * al * q.nasce], 1); } });
    const nada = this.livres(); nada.forEach(cam); for (const p of this.peixes) L.carpa(p, [0, .05, .1, .28 * al], 1, 5, 11);
    nada.forEach((p, i) => { if (i === this.foco) for (let d = 0; d < 6; d++) L.carpa(p, [1, 1, .8, .8 * al], 1, Math.cos(d * 1.047) * 3.5, Math.sin(d * 1.047) * 3.5); const x = p.susto > 0 ? Math.sin(p.susto * 60) * 4 * p.susto * 2 : 0; L.carpa(p, B, 0, x); });
    for (const p of this.peixes) if (p.modo === 'vai') { const q = this.flores[p.flor]; L.carpa(p, [1, 1, 1, al * (q.abre < 0 ? 1 : Math.max(0, 1 - q.abre * 3))], 0); }
    this.flores.forEach((q, a) => { if (q.abre < 0) return; const [x, y] = f.flor[a], c = COR[q.k], k = q.abre, t = f.r * 2.5 * mola(Math.min(1, k * 2)) * (k > .8 ? 1 - (k - .8) * 5 : 1); L.figura('luz', x, y, t * 1.8, 0, [...c, .6 * (1 - k) * al], 0); if (t > 1) L.figura('lotus', x, y, t, k * .8, [1 + (c[0] - 1) * .3, 1 + (c[1] - 1) * .3, 1 + (c[2] - 1) * .3, al], 0); });
  }

  // ---------- quadro: e = o que a rolagem diz ----------
  quadro(dt, e) {
    if (!this.pronto) return; const L = this.L; this.t += dt; this.jogo = e.jogo > .9; L.de = e.de; L.para = e.para; L.raio = e.raio; L.passo(dt);
    L.camadas = [() => {
      const vai = Math.abs(e.anda) * .02;
      if (e.roda < 3) { const C = [], c = Math.cos(this.g || 0), s = Math.sin(this.g || 0);
        for (const p of this.roda) { const m = p.marcas, i = Math.min(2, Math.floor(e.roda)), q = e.roda - i; p.s = m[i] + (m[i + 1] - m[i]) * q; if (p.s <= 0 || p.s >= m[3]) continue; p.cam.L.forEach((o, j) => { const b = p.base[j]; o[0] = this.X + b[0] * c - b[1] * s; o[1] = this.Y + b[0] * s + b[1] * c; }); p.fase += dt * (3 + (e.roda > 2 ? 10 : 0)) + vai; p.amp = e.roda > 2 ? 1.4 : .8; C.push(p); }
        for (const p of C) L.carpa(p, [0, .05, .1, .28], 1, 6, 14); for (const p of C) L.carpa(p, Lago.BRANCO, 0); }
      if (e.passeio > 0 && e.passeio < 1) { const C = []; for (const p of this.cardume) { p.s = (e.passeio * 1.3 - p.atraso * .22) * (p.cam.total + p.len) + Math.sin(this.t * .7 + p.k * 2) * 16; p.fase += dt * 4 + vai; p.amp = 1; if (p.s > 0 && p.s < p.cam.total + p.len) C.push(p); }
        for (const p of C) L.carpa(p, [0, .05, .1, .3], 1, 6, 16); for (const p of C) L.carpa(p, Lago.BRANCO, 0); }
      if (e.jogo > 0) this.desenhaJogo(e.jogo);
    }];
    this.g = (this.g || 0) + dt * .3; if (e.jogo > 0) this.passoJogo(dt); L.desenha();
  }
}
const lim01 = v => Math.min(1, Math.max(0, v)), mola = t => t <= 0 ? 0 : t >= 1 ? 1 : 1 + Math.pow(2, -9 * t) * Math.sin((t * 8 - .75) * 2.094);
const COR = [[.95, .27, .22], [1, .8, .2], [.23, .5, .95], [.2, .22, .32], [.4, .78, .28], [.52, .33, .86], [1, .52, .72], [1, .55, .15]];
