// © 2026 Bolim Games. Todos os direitos reservados.
// Gerado por monta_lago.py a partir do lago.js do jogo: não editar aqui.
// Desenho do lago (WebGL): fundo com água viva, carpas que dobram o corpo pelo caminho, flores, margem e partículas.
// Não conhece as regras: app.js diz quem vai para onde. Medidas em pontos da tela.
(function () {
  'use strict';
  const TAU = Math.PI * 2, lim = (v, a, b) => v < a ? a : v > b ? b : v, mix = (a, b, t) => a + (b - a) * t, suave = t => t * t * (3 - 2 * t);
  const SEG = 16, ESP = new Float32Array(34), MAX_Q = 6000;

  const VS = `attribute vec2 p;attribute vec2 u;attribute vec4 c;attribute float f;uniform vec2 r;varying vec2 vu;varying vec4 vc;varying float vf;void main(){vu=u;vc=c;vf=f;gl_Position=vec4(p.x/r.x*2.-1.,1.-p.y/r.y*2.,0.,1.);}`;
  const FS = `precision mediump float;varying vec2 vu;varying vec4 vc;varying float vf;uniform sampler2D t;void main(){vec4 a=texture2D(t,vu);vec3 k=mix(a.rgb*vc.rgb,vc.rgb*a.a,vf);gl_FragColor=vec4(k*vc.a,a.a*vc.a);}`;
  // Fundo: a imagem ondula no meio (água) e fica parada nas bordas (pedras e folhas). Ondas de toque: rip[i] = x, y, idade, força.
  const VF = `attribute vec2 p;varying vec2 v;void main(){v=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}`;
  const FF = `precision highp float;varying vec2 v;uniform sampler2D t;uniform vec2 r;uniform vec4 q;uniform float s;uniform vec4 rip[8];uniform float calmo;uniform vec4 b;uniform float br;uniform sampler2D t2;uniform vec3 m2;uniform float gira;vec3 pega(sampler2D a,vec2 u){return texture2D(a,mix(u,vec2(u.y,1.-u.x),gira)).rgb;}
  float onda(vec2 p,float a){return sin(p.x*a+s*1.1)+sin(p.y*a*1.13-s*.9)+sin((p.x+p.y)*a*.71+s*.7);}
  void main(){vec2 p=v*r;float m=smoothstep(0.,r.x*.17,min(p.x,r.x-p.x))*smoothstep(0.,r.x*.2,min(p.y,r.y-p.y)+r.x*.06);
  vec2 d=vec2(onda(p,.021),onda(p.yx+40.,.019))*1.5*m*calmo;float luz=0.;
  for(int i=0;i<8;i++){vec4 g=rip[i];if(g.w>0.){vec2 e=p-g.xy;float l=length(e),R=g.z*190.;float x=(l-R)/15.;float w=exp(-x*x)*g.w*(1.-g.z);d+=e/(l+.01)*w*9.*m;luz+=w*.5*m;}}
  vec2 e2=p-m2.xy;float l2=length(e2),b2=exp(-pow((l2-m2.z)/70.,2.))*step(1.,m2.z);d+=e2/(l2+.01)*b2*34.;luz+=b2*.2;vec2 uv=((p+d)*q.xy+q.zw);vec3 c=pega(t,uv);if(m2.z>1.)c=mix(pega(t2,uv),c,smoothstep(m2.z-16.,m2.z+16.,l2));
  vec2 z=p*.017;float k=0.;for(int i=0;i<3;i++){float n=float(i)+1.;z+=vec2(cos(s*.35/n+z.y*1.7),sin(s*.3/n+z.x*1.5))*.75;k+=1./abs(length(vec2(sin(z.x*n+s*.2),cos(z.y*n-s*.17)))*2.6+.12);}
  k=pow(k*.16,2.6);c+=vec3(.75,.95,.85)*min(k,.8)*.2*m*calmo;c+=luz*vec3(.8,1.,1.);
  // Sombra leve onde fica o tabuleiro: as carpas ganham contraste em qualquer lago
  vec2 h=abs(p-b.xy)-b.zw+br;float dd=length(max(h,0.))+min(max(h.x,h.y),0.)-br;c=mix(c,c*vec3(.62,.76,.82),(1.-smoothstep(-26.,20.,dd))*.62*step(1.,b.z));
  gl_FragColor=vec4(c,1.);}`;

  class Lago {
    constructor(tela) {
      this.tela = tela;
      const gl = this.gl = tela.getContext('webgl', { alpha: false, antialias: true, premultipliedAlpha: true, powerPreference: 'high-performance' });
      this.t = 0; this.calmo = 1; this.peixes = []; this.soltos = []; this.part = []; this.ondas = []; this.camadas = []; this.tab = [0, 0, 0, 0]; this.textos = {};
      if (!gl) return;
      this.monta();
      tela.addEventListener('webglcontextlost', e => { e.preventDefault(); this.perdido = true; });
      tela.addEventListener('webglcontextrestored', () => { this.perdido = false; this.monta(); if (this.atlasImg) this.poeAtlas(this.atlasImg, this.mapa); if (this.fundosImg) this.fundos(this.fundosImg); });
    }
    monta() {
      const gl = this.gl, prog = (v, f) => { const p = gl.createProgram(); for (const [t, s] of [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]]) { const h = gl.createShader(t); gl.shaderSource(h, s); gl.compileShader(h); if (!gl.getShaderParameter(h, gl.COMPILE_STATUS) && !gl.isContextLost()) throw Error(gl.getShaderInfoLog(h)); gl.attachShader(p, h); } gl.linkProgram(p); return p; };
      this.pf = prog(VF, FF); this.ps = prog(VS, FS);
      this.uf = {}; for (const n of ['t', 'r', 'q', 's', 'rip', 'calmo', 'b', 'br', 't2', 'm2', 'gira']) this.uf[n] = gl.getUniformLocation(this.pf, n);
      this.us = { r: gl.getUniformLocation(this.ps, 'r'), t: gl.getUniformLocation(this.ps, 't') };
      this.bq = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, this.bq); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
      this.v = new Float32Array(MAX_Q * 4 * 9); this.n = 0; this.bv = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, this.bv); gl.bufferData(gl.ARRAY_BUFFER, this.v.byteLength, gl.DYNAMIC_DRAW);
      const ix = new Uint16Array(MAX_Q * 6); for (let i = 0; i < MAX_Q; i++) ix.set([0, 1, 2, 2, 1, 3].map(k => k + i * 4), i * 6);
      this.bi = gl.createBuffer(); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, this.bi); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, ix, gl.STATIC_DRAW);
      gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
      this.tf = this.tx = null; this.medida(this.w, this.h, this.d);
    }
    textura(img, mip) { const gl = this.gl, t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, img); for (const k of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T]) gl.texParameteri(gl.TEXTURE_2D, k, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR); if (mip) gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, mip ? gl.LINEAR_MIPMAP_LINEAR : gl.LINEAR); return t; }
    /** img: atlas quadrado (potência de 2); mapa: nome -> [x, y, w, h] em pixels do atlas. */
    poeAtlas(img, mapa) { this.atlasImg = img; this.mapa = mapa; if (!this.gl) return; if (this.tx) this.gl.deleteTexture(this.tx); this.tx = this.textura(img, true); this.at = img.width; }
    fundos(imgs) { this.fundosImg = imgs; this.fundoImg = imgs[0]; if (!this.gl) return; this.tfs = imgs.map(i => this.textura(i, false)); this.tf = this.tfs[0]; this.de = 0; this.para = 0; this.raio = [0, 0, 0]; }
    medida(w, h, d) { this.w = w; this.h = h; this.d = d; if (!w || !this.gl) return; const W = Math.round(w * d), H = Math.round(h * d); if (this.tela.width !== W || this.tela.height !== H) { this.tela.width = W; this.tela.height = H; } this.gl.viewport(0, 0, W, H); }

    // ---- caminho: pontos com cantos arredondados e comprimento acumulado ----
    static caminho(pts, raio) {
      const L = [], poe = (x, y) => { const u = L[L.length - 1]; if (!u || Math.hypot(u[0] - x, u[1] - y) > .05) L.push([x, y, 0]); };
      pts.forEach((p, i) => {
        const a = pts[i - 1], b = pts[i + 1]; if (!a || !b) return poe(p[0], p[1]);
        const la = Math.hypot(p[0] - a[0], p[1] - a[1]), lb = Math.hypot(b[0] - p[0], b[1] - p[1]), r = Math.min(p[2] || raio, la / 2, lb / 2); if (r < .5) return poe(p[0], p[1]);
        const x0 = p[0] + (a[0] - p[0]) / la * r, y0 = p[1] + (a[1] - p[1]) / la * r, x1 = p[0] + (b[0] - p[0]) / lb * r, y1 = p[1] + (b[1] - p[1]) / lb * r;
        for (let k = 0; k <= 8; k++) { const t = k / 8, m = 1 - t; poe(m * m * x0 + 2 * m * t * p[0] + t * t * x1, m * m * y0 + 2 * m * t * p[1] + t * t * y1); }
      });
      let s = 0; for (let i = 1; i < L.length; i++) L[i][2] = s += Math.hypot(L[i][0] - L[i - 1][0], L[i][1] - L[i - 1][1]);
      return { L, total: s };
    }
    /** Ponto e direção a s de distância do começo. Antes do começo e depois do fim: segue reto, ou na roda da flor. */
    static em(c, s, o) {
      const L = c.L, n = L.length; let i;
      if (s >= c.total && c.roda) { const g = c.roda, a = g.a0 - (s - c.total) / g.r; o.x = g.x + Math.cos(a) * g.r; o.y = g.y + Math.sin(a) * g.r; o.dx = Math.sin(a); o.dy = -Math.cos(a); return o; }
      if (s <= 0) i = 1; else if (s >= c.total) i = n - 1; else { let a = 1, b = n - 1; while (a < b) { const m = (a + b) >> 1; if (L[m][2] < s) a = m + 1; else b = m; } i = a; }
      const p = L[i - 1], q = L[i], l = q[2] - p[2] || 1, k = (s - p[2]) / l; o.dx = (q[0] - p[0]) / l; o.dy = (q[1] - p[1]) / l; o.x = p[0] + o.dx * l * k; o.y = p[1] + o.dy * l * k; return o;
    }

    // ---- lote de figuras ----
    quad(x0, y0, x1, y1, x2, y2, x3, y3, u0, v0, u1, v1, u2, v2, u3, v3, c, f) {
      if (this.n >= MAX_Q) return; let k = this.n++ * 36; const v = this.v, P = [x0, y0, u0, v0, x1, y1, u1, v1, x2, y2, u2, v2, x3, y3, u3, v3];
      for (let i = 0; i < 16; i += 4) { v[k++] = P[i]; v[k++] = P[i + 1]; v[k++] = P[i + 2]; v[k++] = P[i + 3]; v[k++] = c[0]; v[k++] = c[1]; v[k++] = c[2]; v[k++] = c[3]; v[k++] = f; }
    }
    figura(nome, x, y, w, giro = 0, c = BRANCO, f = 0, h) {
      const m = this.mapa[nome]; if (!m) return; const A = this.at, H = (h ?? w * m[3] / m[2]) / 2, W = w / 2, C = Math.cos(giro), S = Math.sin(giro);
      const a = m[0] / A, b = m[1] / A, d = (m[0] + m[2]) / A, e = (m[1] + m[3]) / A;
      this.quad(x - W * C + H * S, y - W * S - H * C, x + W * C + H * S, y + W * S - H * C, x - W * C - H * S, y - W * S + H * C, x + W * C - H * S, y + W * S + H * C, a, b, d, b, a, e, d, e, c, f);
    }
    /** Carpa: tira de SEG pedaços que segue o caminho; o rabo balança mais que a cabeça. */
    carpa(p, c, f, ox = 0, oy = 0, gordo = 1) {
      const m = this.mapa['k' + p.k], A = this.at, L = p.len, o = TMP, cab = p.s;
      let ax, ay, bx, by, u; const E = ESP;
      for (let i = 0; i <= SEG; i++) { Lago.em(p.cam, cab - L * (1 - i / SEG), o); E[i * 2] = o.x; E[i * 2 + 1] = o.y; }
      for (let i = 0; i <= SEG; i++) {
        // Direção tirada dos vizinhos: com a do pedacinho só, a borda da carpa sai serrilhada na curva
        const t = i / SEG, d = Math.max(0, i - 3) * 2, e = Math.min(SEG, i + 3) * 2, vx = E[e] - E[d], vy = E[e + 1] - E[d + 1], l = Math.hypot(vx, vy) || 1, nx = -vy / l, ny = vx / l;
        const bal = Math.sin(p.fase - t * 4.2) * p.amp * L * (.012 + .1 * (1 - t) * (1 - t)), W = p.larg / 2 * gordo;
        const X = E[i * 2] + nx * bal + ox, Y = E[i * 2 + 1] + ny * bal + oy, x0 = X - nx * W, y0 = Y - ny * W, x1 = X + nx * W, y1 = Y + ny * W, U = (m[0] + m[2] * t) / A;
        if (i) this.quad(ax, ay, x0, y0, bx, by, x1, y1, u, m[1] / A, U, m[1] / A, u, (m[1] + m[3]) / A, U, (m[1] + m[3]) / A, c, f);
        ax = x0; ay = y0; bx = x1; by = y1; u = U;
      }
    }
    onda(x, y, forca = 1) { if (this.ondas.length > 7) this.ondas.shift(); this.ondas.push({ x, y, t: 0, f: forca }); }
    solta(tipo, x, y, n, o = {}) { if (this.calmo < 1) n = Math.ceil(n / 3); for (let i = 0; i < n && this.part.length < 260; i++) { const a = Math.random() * TAU, v = (o.v || 60) * (.4 + Math.random() * .8); this.part.push({ tipo, x, y, vx: Math.cos(a) * v, vy: Math.sin(a) * v + (o.sobe || 0), g: Math.random() * TAU, vg: (Math.random() - .5) * 5, t: -(o.atraso || 0) - Math.random() * (o.espalha || 0), dur: (o.dur || .9) * (.7 + Math.random() * .6), tam: (o.tam || 14) * (.6 + Math.random() * .7), c: o.c || BRANCO, freio: o.freio ?? 2.2 }); } }

    // ---- quadro ----
    passo(dt) {
      this.t += dt * (this.calmo < 1 ? .35 : 1);
      for (const o of this.ondas) o.t += dt / 1.1; this.ondas = this.ondas.filter(o => o.t < 1);
      for (const p of this.part) { p.t += dt; if (p.t > 0) { const k = Math.exp(-p.freio * dt); p.vx *= k; p.vy *= k; p.x += p.vx * dt; p.y += p.vy * dt; p.g += p.vg * dt; } } this.part = this.part.filter(p => p.t < p.dur);
    }
    desenha() {
      const gl = this.gl; if (!gl || this.perdido || !this.tf || !this.tx || !this.w) return;
      gl.useProgram(this.pf); gl.disable(gl.BLEND); gl.bindBuffer(gl.ARRAY_BUFFER, this.bq); gl.enableVertexAttribArray(0); gl.bindAttribLocation(this.pf, 0, 'p'); gl.vertexAttribPointer(gl.getAttribLocation(this.pf, 'p'), 2, gl.FLOAT, false, 0, 0);
      gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, this.tfs[this.para]); gl.uniform1i(this.uf.t2, 1); gl.uniform3fv(this.uf.m2, this.raio); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, this.tfs[this.de]); gl.uniform1i(this.uf.t, 0);
      const I0 = this.fundoImg, vira = this.w > this.h, I = vira ? { width: I0.height, height: I0.width } : I0; gl.uniform1f(this.uf.gira, vira ? 1 : 0); const e = Math.max(this.w / I.width, this.h / I.height), qx = 1 / (I.width * e), qy = 1 / (I.height * e);
      gl.uniform2f(this.uf.r, this.w, this.h); gl.uniform4f(this.uf.q, qx, qy, (1 - this.w * qx) / 2, (1 - this.h * qy) / 2); gl.uniform1f(this.uf.s, this.t % 6283); gl.uniform1f(this.uf.calmo, this.calmo); gl.uniform4fv(this.uf.b, this.tab.slice(0, 4)); gl.uniform1f(this.uf.br, this.tab[4] || 0);
      const R = new Float32Array(32); this.ondas.forEach((o, i) => R.set([o.x, o.y, o.t, o.f], i * 4)); gl.uniform4fv(this.uf.rip, R);
      gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
      this.n = 0; for (const c of this.camadas) c(this);
      for (const p of this.part) if (p.t > 0) { const k = p.t / p.dur; this.figura(p.tipo, p.x, p.y, p.tam * (p.tipo === 'bolha' ? .6 + k * .7 : 1), p.g, [p.c[0], p.c[1], p.c[2], (1 - k * k) * p.c[3]], 0); }
      this.despeja();
    }
    despeja() {
      const gl = this.gl; if (!this.n) return; gl.enable(gl.BLEND); gl.useProgram(this.ps); gl.bindTexture(gl.TEXTURE_2D, this.tx); gl.uniform2f(this.us.r, this.w, this.h);
      gl.bindBuffer(gl.ARRAY_BUFFER, this.bv); gl.bufferSubData(gl.ARRAY_BUFFER, 0, this.v.subarray(0, this.n * 36)); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, this.bi);
      let o = 0; for (const [n, q] of [['p', 2], ['u', 2], ['c', 4], ['f', 1]]) { const a = gl.getAttribLocation(this.ps, n); gl.enableVertexAttribArray(a); gl.vertexAttribPointer(a, q, gl.FLOAT, false, 36, o); o += q * 4; }
      gl.drawElements(gl.TRIANGLES, this.n * 6, gl.UNSIGNED_SHORT, 0); this.n = 0;
      for (const n of ['p', 'u', 'c', 'f']) gl.disableVertexAttribArray(gl.getAttribLocation(this.ps, n));
    }
  }
  const BRANCO = [1, 1, 1, 1], TMP = { x: 0, y: 0, dx: 0, dy: 0 };
  Object.assign(Lago, { TAU, lim, mix, suave, BRANCO });
  window.Lago = Lago;
})();
