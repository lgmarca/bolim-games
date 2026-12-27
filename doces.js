// © 2026 Bolim Games. Tabuleiro de doces da página: trocar vizinhos, juntar três, cair e encher de novo.
// A regra (Regra) não conhece a tela, e por isso é testada com: node teste_doces.js
const Regra = {
  N: 7, K: 6,
  sorteia(r = Math.random) {
    const { N, K } = Regra; let g;
    do {
      g = [];
      for (let i = 0; i < N * N; i++) {
        let k; do k = Math.floor(r() * K);
        while ((i % N > 1 && g[i - 1] === k && g[i - 2] === k) || (i >= 2 * N && g[i - N] === k && g[i - 2 * N] === k));
        g.push(k);
      }
    } while (!Regra.jogada(g));
    return g;
  },
  trios(g) {
    const N = Regra.N, s = new Set();
    for (let l = 0; l < N; l++) for (let c = 0; c < N; c++) {
      const i = l * N + c;
      if (c < N - 2 && g[i] === g[i + 1] && g[i] === g[i + 2]) s.add(i).add(i + 1).add(i + 2);
      if (l < N - 2 && g[i] === g[i + N] && g[i] === g[i + 2 * N]) s.add(i).add(i + N).add(i + 2 * N);
    }
    return s;
  },
  vizinhos(a, b) { const N = Regra.N; return Math.abs(a % N - b % N) + Math.abs(Math.floor(a / N) - Math.floor(b / N)) === 1; },
  // Troca que mais junta doces, ou null se não houver nenhuma.
  jogada(g) {
    const N = Regra.N; let melhor = null, n = 0;
    for (let i = 0; i < N * N; i++) for (const j of [i + 1, i + N]) {
      if (j >= N * N || !Regra.vizinhos(i, j)) continue;
      const t = g.slice(); [t[i], t[j]] = [t[j], t[i]];
      const q = Regra.trios(t).size;
      if (q > n) { n = q; melhor = [i, j]; }
    }
    return melhor;
  },
};

class Doces {
  constructor(tela, imagens, placar, vivo) {
    Object.assign(this, { tela, imagens, placar, vivo, x: tela.getContext('2d'), visivel: !vivo, jogou: false, pontos: 0, estado: 'livre', t: 0, parado: 0, combo: 0, faiscas: [], textos: [], sel: -1, cursor: -1 });
    this.p = Regra.sorteia().map((k, i) => ({ k, x: i % 7, y: Math.floor(i / 7) - 9 - (i % 7) * 0.5, v: 0, s: 1 }));
    this.estado = 'cai';
    let ini = -1, px, py;
    const casa = e => { const r = tela.getBoundingClientRect(), c = Math.floor((e.clientX - r.x) / r.width * 7), l = Math.floor((e.clientY - r.y) / r.height * 7); return c >= 0 && c < 7 && l >= 0 && l < 7 ? l * 7 + c : -1; };
    tela.addEventListener('pointerdown', e => {
      this.assume(); const i = casa(e); tela.setPointerCapture(e.pointerId); this.cursor = -1;
      if (this.sel >= 0 && i >= 0 && Regra.vizinhos(this.sel, i)) { this.troca(this.sel, i); ini = -1; return; }
      ini = this.sel = i; px = e.clientX; py = e.clientY;
    });
    tela.addEventListener('pointermove', e => {
      if (ini < 0) return;
      const dx = e.clientX - px, dy = e.clientY - py, lado = tela.clientWidth / 7;
      if (Math.max(Math.abs(dx), Math.abs(dy)) < lado * 0.4) return;
      this.empurra(ini, Math.abs(dx) > Math.abs(dy) ? [Math.sign(dx), 0] : [0, Math.sign(dy)]); ini = -1;
    });
    for (const n of ['pointerup', 'pointercancel']) tela.addEventListener(n, () => { ini = -1; });
    tela.addEventListener('keydown', e => {
      const d = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key];
      if (d) {
        e.preventDefault(); this.assume();
        if (this.cursor < 0) { this.cursor = 24; return; }
        if (this.sel >= 0) return this.empurra(this.sel, d);
        const c = this.cursor % 7 + d[0], l = Math.floor(this.cursor / 7) + d[1];
        if (c >= 0 && c < 7 && l >= 0 && l < 7) this.cursor = l * 7 + c;
      } else if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); this.assume(); this.sel = this.sel >= 0 ? -1 : this.cursor; }
    });
    tela.addEventListener('blur', () => { this.cursor = -1; });
  }
  assume() { this.parado = 0; if (!this.jogou) { this.jogou = true; this.pontos = 0; this.placar.textContent = '0'; } }
  empurra(i, [dx, dy]) {
    const c = i % 7 + dx, l = Math.floor(i / 7) + dy;
    if (c >= 0 && c < 7 && l >= 0 && l < 7) { if (this.cursor >= 0) this.cursor = l * 7 + c; this.troca(i, l * 7 + c); }
  }
  troca(a, b) {
    this.sel = -1; if (this.estado !== 'livre') return;
    [this.p[a], this.p[b]] = [this.p[b], this.p[a]]; this.par = [a, b]; this.estado = 'troca'; this.t = 0; this.combo = 0;
  }
  tipos() { return this.p.map(d => d.k); }
  estoura(s) {
    this.combo++; this.estado = 'estoura'; this.t = 0; this.fora = s;
    const ganho = s.size * 10 * this.combo; this.pontos += ganho; this.placar.textContent = this.pontos.toLocaleString(document.documentElement.lang);
    let mx = 0, my = 0;
    for (const i of s) {
      const c = i % 7 + 0.5, l = Math.floor(i / 7) + 0.5; mx += c / s.size; my += l / s.size;
      if (this.vivo) for (let n = 0; n < 9; n++) { const a = Math.random() * 6.3, f = 1.5 + Math.random() * 5; this.faiscas.push({ x: c, y: l, vx: Math.cos(a) * f, vy: Math.sin(a) * f - 2, t: 0, r: 0.04 + Math.random() * 0.07, k: this.p[i].k }); }
    }
    this.textos.push({ x: mx, y: my, t: 0, s: '+' + ganho });
  }
  passo(dt) {
    this.t += dt; this.parado += dt;
    const livre = this.estado === 'livre';
    if (this.estado === 'troca' || this.estado === 'volta') {
      const f = 1 - Math.exp(-dt * 22);
      this.p.forEach((d, i) => { d.x += (i % 7 - d.x) * f; d.y += (Math.floor(i / 7) - d.y) * f; });
      if (this.t > 0.2) {
        const s = this.estado === 'troca' ? Regra.trios(this.tipos()) : new Set();
        if (s.size) this.estoura(s);
        else if (this.estado === 'troca') { const [a, b] = this.par; [this.p[a], this.p[b]] = [this.p[b], this.p[a]]; this.estado = 'volta'; this.t = 0; }
        else this.estado = 'livre';
      }
    } else if (this.estado === 'estoura') {
      const q = Math.min(this.t / 0.2, 1);
      for (const i of this.fora) this.p[i].s = q < 0.35 ? 1 + q * 0.6 : Math.max(0, 1.21 * (1 - (q - 0.35) / 0.65));
      if (q === 1) {
        for (let c = 0; c < 7; c++) {
          const fica = []; for (let l = 0; l < 7; l++) if (!this.fora.has(l * 7 + c)) fica.push(this.p[l * 7 + c]);
          const n = 7 - fica.length;
          for (let j = 0; j < n; j++) fica.unshift({ k: Math.floor(Math.random() * 6), x: c, y: -1.2 - j * 1.1, v: 0, s: 1 });
          fica.forEach((d, l) => { this.p[l * 7 + c] = d; });
        }
        this.estado = 'cai';
      }
    } else if (this.estado === 'cai') {
      let anda = false;
      this.p.forEach((d, i) => {
        const y = Math.floor(i / 7); d.x = i % 7;
        d.v += 52 * dt; d.y += d.v * dt;
        if (d.y >= y) { d.y = y; d.v = d.v > 5 ? -d.v * 0.22 : 0; }
        if (d.y < y || d.v) anda = true;
      });
      if (!anda) {
        const s = Regra.trios(this.tipos());
        if (s.size) this.estoura(s);
        else {
          this.estado = 'livre'; this.t = 0;
          if (!Regra.jogada(this.tipos())) { Regra.sorteia().forEach((k, i) => { this.p[i] = { k, x: i % 7, y: Math.floor(i / 7) - 8, v: 0, s: 1 }; }); this.estado = 'cai'; }
        }
      }
    } else if (livre && this.vivo && !this.jogou && this.t > 0.9) this.troca(...Regra.jogada(this.tipos()));
    // Quem parou de jogar recebe uma dica: dois doces balançam.
    if (this.estado === 'livre' && this.jogou && this.parado > 6) this.dica ??= Regra.jogada(this.tipos()); else this.dica = null;
    for (const f of this.faiscas) { f.t += dt; f.vy += 14 * dt; f.x += f.vx * dt; f.y += f.vy * dt; }
    this.faiscas = this.faiscas.filter(f => f.t < 0.6);
    for (const f of this.textos) f.t += dt;
    this.textos = this.textos.filter(f => f.t < 0.9);
    this.desenha();
  }
  desenha() {
    const { tela, x } = this, L = tela.clientWidth, z = Math.min(devicePixelRatio || 1, 2), u = L / 7;
    if (!L) return;
    if (tela.width !== Math.round(L * z)) tela.width = tela.height = Math.round(L * z);
    x.setTransform(z, 0, 0, z, 0, 0); x.clearRect(0, 0, L, L);
    for (let i = 0; i < 49; i++) { x.fillStyle = (i % 7 + Math.floor(i / 7)) % 2 ? '#fff3dcf0' : '#ffe9c9f0'; x.fillRect(i % 7 * u, Math.floor(i / 7) * u, u + 0.5, u + 0.5); }
    const agora = performance.now() / 1000;
    this.p.forEach((d, i) => {
      if (d.y < -1 || d.s <= 0) return;
      let g = 0, s = d.s * 0.94;
      if (i === this.sel) s *= 1.1 + Math.sin(agora * 9) * 0.04;
      if (this.dica?.includes(i)) g = Math.sin(agora * 14) * 0.16 * Math.max(0, Math.sin(agora * 2));
      x.save(); x.translate((d.x + 0.5) * u, (d.y + 0.5) * u); x.rotate(g); x.scale(s, s);
      const m = this.imagens[d.k]; if (m.naturalWidth) x.drawImage(m, -u / 2, -u / 2, u, u); x.restore();
    });
    if (this.cursor >= 0) { x.strokeStyle = '#00694f'; x.lineWidth = 4; x.strokeRect(this.cursor % 7 * u + 2, Math.floor(this.cursor / 7) * u + 2, u - 4, u - 4); }
    const cor = ['#e0203f', '#ff9d1e', '#5fd12f', '#1e78ee', '#a05be8', '#a85d22'];
    for (const f of this.faiscas) { x.globalAlpha = 1 - f.t / 0.6; x.fillStyle = cor[f.k]; x.beginPath(); x.arc(f.x * u, f.y * u, f.r * u, 0, 7); x.fill(); }
    x.textAlign = 'center'; x.font = `700 ${u * 0.62}px Inter, Arial, sans-serif`; x.lineJoin = 'round';
    for (const f of this.textos) { x.globalAlpha = Math.min(1, (0.9 - f.t) * 3); x.lineWidth = u * 0.16; x.strokeStyle = '#fff'; x.fillStyle = '#6b1236'; const y = (f.y - f.t * 0.9) * u; x.strokeText(f.s, f.x * u, y); x.fillText(f.s, f.x * u, y); }
    x.globalAlpha = 1;
  }
}
if (typeof module !== 'undefined') module.exports = Regra;
