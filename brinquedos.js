// © 2026 Bolim Games. Os objetos da abertura podem ser pegos, arrastados e jogados.
// Mola com X e Y separados, sempre a partir da posição atual: dá para pegar de novo no meio do movimento.
(() => {
  const calmo = matchMedia('(prefers-reduced-motion: reduce)');
  const area = document.querySelector('.abre');
  if (!area) return;
  const projeta = (v, d = 0.994) => (v / 1000) * d / (1 - d); // onde o impulso termina
  for (const el of area.querySelectorAll('.coisa')) {
    const p = { x: 0, y: 0, vx: 0, vy: 0, ax: 0, ay: 0 };
    let raf = 0, dedo = null, rastro = [], x0, y0;
    const desenha = () => { el.style.transform = `rotate(calc(-1 * var(--r))) translate(${p.x}px, ${p.y}px) rotate(var(--r))`; };
    // Mantém o objeto dentro da abertura, medido sem o deslocamento atual.
    const limites = () => {
      const m = 12, l = el.offsetWidth / 2 + m, a = el.offsetHeight / 2 + m, cx = el.offsetLeft, cy = el.offsetTop;
      return { x1: l - cx, x2: area.clientWidth - l - cx, y1: a - cy, y2: area.clientHeight - a - cy };
    };
    const prende = (v, a, b) => Math.min(Math.max(v, a), b);
    const solta = (vx, vy) => {
      const b = limites(), forte = Math.hypot(vx, vy) > 300;
      p.ax = prende(p.x + projeta(vx), b.x1, b.x2); p.ay = prende(p.y + projeta(vy), b.y1, b.y2);
      if (calmo.matches) { p.x = p.ax; p.y = p.ay; return desenha(); }
      p.vx = vx; p.vy = vy;
      const w = 2 * Math.PI / 0.45, z = forte ? 0.8 : 1; let antes = performance.now();
      const passo = t => {
        let dt = Math.min((t - antes) / 1000, 0.032); antes = t;
        for (const h = dt / 4, n = [1, 2, 3, 4]; n.pop();) for (const e of ['x', 'y']) {
          p['v' + e] += (-w * w * (p[e] - p['a' + e]) - 2 * z * w * p['v' + e]) * h; p[e] += p['v' + e] * h;
        }
        const parado = Math.hypot(p.x - p.ax, p.y - p.ay) < 0.3 && Math.hypot(p.vx, p.vy) < 5;
        if (parado) { p.x = p.ax; p.y = p.ay; }
        desenha(); raf = parado ? 0 : requestAnimationFrame(passo);
      };
      raf = requestAnimationFrame(passo);
    };
    el.addEventListener('pointerdown', e => {
      if (e.button || dedo !== null) return;
      e.preventDefault(); cancelAnimationFrame(raf); dedo = e.pointerId; el.setPointerCapture(dedo); el.classList.add('pega');
      x0 = e.clientX - p.x; y0 = e.clientY - p.y; rastro = [[e.timeStamp, e.clientX, e.clientY]];
    });
    el.addEventListener('pointermove', e => {
      if (e.pointerId !== dedo) return;
      p.x = e.clientX - x0; p.y = e.clientY - y0; desenha();
      rastro.push([e.timeStamp, e.clientX, e.clientY]); rastro = rastro.filter(r => e.timeStamp - r[0] < 90);
    });
    const fim = e => {
      if (e.pointerId !== dedo) return;
      dedo = null; el.classList.remove('pega');
      const a = rastro[0], b = rastro.at(-1), dt = b && a ? (b[0] - a[0]) / 1000 : 0, velho = !b || e.timeStamp - b[0] > 90;
      dt > 0 && !velho ? solta((b[1] - a[1]) / dt, (b[2] - a[2]) / dt) : solta(0, 0);
    };
    el.addEventListener('pointerup', fim); el.addEventListener('pointercancel', fim);
    addEventListener('resize', () => { if (dedo === null && (p.x || p.y)) { cancelAnimationFrame(raf); solta(0, 0); } });
  }
})();
