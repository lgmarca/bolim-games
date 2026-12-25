"""Prepara a arte e o desenhista do lago do Koi Blast! para a página. Uso: python monta_lago.py (o jogo tem de estar em ../09_KoiBlast)
Gera koi-arte.js (imagens embutidas: o WebGL não lê imagem solta quando a página é aberta por duplo clique) e koi-lago.js (o lago.js do jogo com um segundo fundo)."""
import base64, io, json, os, re
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); J = os.path.join(AQUI, "../09_KoiBlast/v0.0.1/codigo/web/")
s = open(J + "arte.js", encoding="utf-8").read(); mapa = json.loads(re.search(r'"mapa": (\{.*?\}), "fundos"', s).group(1)); imgs = re.findall(r"data:image/\w+;base64,([A-Za-z0-9+/=]+)", s)
abre = lambda b: Image.open(io.BytesIO(base64.b64decode(b)))
def texto(im, q, **k): f = io.BytesIO(); im.save(f, "WEBP", quality=q, method=6, **k); return "data:image/webp;base64," + base64.b64encode(f.getvalue()).decode()
A = abre(imgs[0]).convert("RGBA"); novo = Image.new("RGBA", (1024, 1024)); m = {}; x = y = alto = 0
for n, w in [(f"k{i}", 336) for i in range(8)] + [("lotus", 250), ("bacia", 250), ("disco", 120), ("folha", 150), ("luz", 100), ("sombra", 100), ("petala", 48), ("brilho", 64), ("bolha", 48)]:
    a, b, c, d = mapa[n]; h = round(w * d / c); 
    if x + w + 4 > 1024: x = 0; y += alto + 4; alto = 0
    novo.paste(A.crop((a, b, a + c, b + d)).resize((w, h), 3), (x + 2, y + 2)); m[n] = [x + 2, y + 2, w, h]; x += w + 4; alto = max(alto, h)
assert y + alto < 1024, y + alto
fundos = [texto(abre(imgs[1 + i]).convert("RGB"), 74) for i in (0, 2, 4, 5)]   # jardim, cerejeiras, outono, noite
open(os.path.join(AQUI, "koi-arte.js"), "w", encoding="utf-8", newline="\n").write("// Gerado por monta_lago.py: não editar.\nwindow.KOI_ARTE=" + json.dumps({"atlas": texto(novo, 84), "mapa": m, "fundos": fundos}) + ";\n")
l = open(J + "lago.js", encoding="utf-8").read()
def troca(a, b):
    global l
    assert l.count(a) == 1, (l.count(a), a); l = l.replace(a, b)
troca("// © 2026 Bolim Games. Todos os direitos reservados.\n", "// © 2026 Bolim Games. Todos os direitos reservados.\n// Gerado por monta_lago.py a partir do lago.js do jogo: não editar aqui.\n")
troca("uniform float br;", "uniform float br;uniform sampler2D t2;uniform vec3 m2;uniform float gira;vec3 pega(sampler2D a,vec2 u){return texture2D(a,mix(u,vec2(u.y,1.-u.x),gira)).rgb;}")
troca("vec2 uv=((p+d)*q.xy+q.zw);vec3 c=texture2D(t,uv).rgb;", "vec2 e2=p-m2.xy;float l2=length(e2),b2=exp(-pow((l2-m2.z)/70.,2.))*step(1.,m2.z);d+=e2/(l2+.01)*b2*34.;luz+=b2*.2;vec2 uv=((p+d)*q.xy+q.zw);vec3 c=pega(t,uv);if(m2.z>1.)c=mix(pega(t2,uv),c,smoothstep(m2.z-16.,m2.z+16.,l2));")
troca("'calmo', 'b', 'br']", "'calmo', 'b', 'br', 't2', 'm2', 'gira']")
troca("fundo(img) { this.fundoImg = img; if (!this.gl) return; if (this.tf) this.gl.deleteTexture(this.tf); this.tf = this.textura(img, false); }", "fundos(imgs) { this.fundosImg = imgs; this.fundoImg = imgs[0]; if (!this.gl) return; this.tfs = imgs.map(i => this.textura(i, false)); this.tf = this.tfs[0]; this.de = 0; this.para = 0; this.raio = [0, 0, 0]; }")
troca("if (this.fundoImg) this.fundo(this.fundoImg);", "if (this.fundosImg) this.fundos(this.fundosImg);")
troca("gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, this.tf);", "gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, this.tfs[this.para]); gl.uniform1i(this.uf.t2, 1); gl.uniform3fv(this.uf.m2, this.raio); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, this.tfs[this.de]); gl.uniform1i(this.uf.t, 0);")
troca("const I = this.fundoImg, e", "const I0 = this.fundoImg, vira = this.w > this.h, I = vira ? { width: I0.height, height: I0.width } : I0; gl.uniform1f(this.uf.gira, vira ? 1 : 0); const e")   # tela deitada: o mesmo lago, visto de cima, girado
open(os.path.join(AQUI, "koi-lago.js"), "w", encoding="utf-8", newline="\n").write(l)
print("koi-arte.js", os.path.getsize(os.path.join(AQUI, "koi-arte.js")) // 1024, "KB")
