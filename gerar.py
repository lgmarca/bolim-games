# © 2026 Bolim Games. Monta as 12 páginas (pt na raiz, en/ e es/). Uso: python -I gerar.py
# Os textos ficam só aqui. Depois de mudar um texto, rodar e conferir no navegador.
import os
from html import escape
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
MAIL = "lgmarca@outlook.com.br"
PAG = ["index", "suporte", "privacidade-cotton-rush", "privacidade-tidygo"]
NOME = {"pt": "Português", "en": "English", "es": "Español"}
EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"
REEMBOLSO = "https://reportaproblem.apple.com"

# objeto: x%, y%, largura (vw), giro, e posição no celular (None = só na tela larga)
COISAS = [
    ("algodao", 11, 25, 5.6, -8, 17, 15), ("pato", 25, 13, 5.4, 6, 50, 9), ("coracao", 40, 19, 4.6, -10, None, None),
    ("foguete", 57, 13, 4.2, 14, 83, 16), ("bola", 73, 20, 5.6, 0, 80, 77), ("laco", 89, 17, 4.4, 12, None, None),
    ("raposa", 7, 56, 5.8, -4, 15, 80), ("suspiro", 18, 81, 4.6, 8, 14, 31), ("livro", 33, 86, 5.4, -6, 40, 91),
    ("gomo", 49, 82, 4.4, 10, 62, 79), ("chaleira", 64, 87, 5.4, 4, None, None), ("morango", 80, 80, 4.4, 12, 86, 33),
    ("bota", 93, 55, 4.8, 8, None, None), ("rosquinha", 91, 86, 5.2, -12, None, None), ("amora", 5, 88, 4.2, -6, None, None),
]

T = {
"pt": {
  "jogos": "Jogos", "suporte": "Suporte", "priv": "Privacidade", "pula": "Ir para o conteúdo", "idioma": "Idioma",
  "titulo": "Bolim Games: jogos para iPhone", "desc": "Cotton Rush e TidyGO!, os jogos da Bolim Games para iPhone. Suporte e política de privacidade.",
  "abre": "Dois jogos para iPhone: um cheio de doces, outro cheio de bagunça.",
  "breve": "Em breve para iPhone.",
  "cr": "Tilo achou um fio cor-de-rosa e quer saber onde ele termina. Troque os doces de lugar, junte três iguais e abra caminho por 1.000 fases em 100 capítulos.",
  "tg": "Tem coisa espalhada pela casa toda. Ache as peças que combinam, encha as caixas e deixe cada lugar em ordem, da garagem à piscina.",
  "alt_cr": ["Mapa do Farol de Açúcar, perto da fase 500", "Tabuleiro da fase 60 com doces e gelos", "Mapa das Grutas de Amora, perto da fase 55"],
  "alt_tg": ["Fase da Garagem com ferramentas e tintas espalhadas", "Fase da Piscina com boias e toalhas espalhadas", "Fase da Cozinha com panelas e frutas espalhadas", "Fase da Cafeteria com pães e louças espalhados"],
  "tilo": "Tilo, o ratinho do Cotton Rush, de lenço verde",
  "ajuda_h": "Precisa de ajuda?", "ajuda_p": "Travou, perdeu progresso ou tem uma ideia? Escreva para a gente.",
  "ver_sup": "Ver o suporte",
  "marcas": "iPhone e App Store são marcas da Apple Inc., registradas nos EUA e em outros países e regiões. A Bolim Games não tem ligação com a Apple.",
  "direitos": "© 2026 Bolim Games. Todos os direitos reservados.",
  "sup_h": "Suporte", "sup_p": "Fale com a Bolim Games por e-mail. Serve para problema, dúvida, sugestão ou pedido sobre seus dados.",
  "sup_diz": "Para ajudar mais rápido, conte no e-mail:", "sup_l": ["qual é o jogo;", "o modelo do iPhone e a versão do iOS;", "a fase e o que aconteceu, com uma captura da tela se puder."],
  "assunto": "Suporte Bolim Games",
  "faq_cr": [
    ("Onde fica salvo o meu progresso?", "No seu iPhone. O Cotton Rush não tem conta nem nuvem própria: se você apagar o jogo, o progresso vai junto. Um backup do iPhone pode guardar uma cópia."),
    ("Como apago meus dados?", "No jogo, abra Ajustes e toque em Apagar meus dados. Apagar o app também remove tudo do aparelho."),
    ("Comprei moedas e elas não chegaram. E agora?", f"Feche e abra o jogo com internet. Se não resolver, escreva para nós. A cobrança e o reembolso são feitos pela Apple, em <a href=\"{REEMBOLSO}\">reportaproblem.apple.com</a>."),
    ("Como desligo som, vibração ou animações?", "Em Ajustes você desliga os efeitos, a música e a vibração, e reduz as animações."),
  ],
  "faq_tg": [
    ("Onde fica salvo o meu progresso?", "No seu iPhone. O TidyGO! não tem conta: se você apagar o jogo, as fases concluídas vão junto. Um backup do iPhone pode guardar uma cópia."),
    ("Como apago meus dados?", "No jogo, abra Ajustes e toque em Apagar meus dados. Apagar o app também remove tudo do aparelho."),
    ("Não acho a última peça. O que faço?", "Aproxime a cena com dois dedos e procure atrás de objetos maiores, ou toque na lupa."),
    ("Como mudo o idioma?", "Em Ajustes, toque em Idioma. O jogo tem português e inglês."),
  ],
  "pol": "Política de privacidade", "data": "Atualizada em 24 de dezembro de 2026.",
  "p_cr": ("O Cotton Rush não tem cadastro, não rastreia você e não coleta seus dados pessoais. O que você faz no jogo fica no seu iPhone.", [
    ("O que fica no aparelho", ["Fases, estrelas, moedas, vidas, itens, avatar escolhido e ajustes. Servem só para o jogo continuar de onde você parou.", "O iOS também pode entregar ao jogo relatórios técnicos de travamento e desempenho. Eles ficam guardados no aparelho e não são enviados para nós."]),
    ("Compras", ["As compras de moedas são feitas pela App Store. A Apple cuida do pagamento, e nós não recebemos seu cartão, seu nome nem seu endereço. O jogo recebe da Apple só a confirmação da compra, e nós vemos relatórios de vendas da App Store.", "Vale também a <a href=\"https://www.apple.com/br/legal/privacy/\">política de privacidade da Apple</a>."]),
    ("Avisos", ["Se você ligar o aviso de vidas cheias, o próprio iPhone agenda e mostra a mensagem. Nada passa por um servidor. Você desliga em Ajustes, no jogo ou no iPhone."]),
    ("Anúncios e outras empresas", ["Esta versão não tem anúncios, ferramentas de análise nem código de outras empresas que receba seus dados. Não vendemos nem compartilhamos dados. Se isso mudar, esta política muda antes."]),
  ]),
  "p_tg": ("O TidyGO! não tem cadastro, não rastreia você e não coleta seus dados pessoais. O que você faz no jogo fica no seu iPhone.", [
    ("O que fica no aparelho", ["Partida em andamento, fases concluídas e ajustes, para o jogo continuar de onde você parou. O jogo também conta, por fase, algumas ações da partida. Nada disso é enviado para nós."]),
    ("Permissões", ["O jogo não pede acesso a câmera, microfone, fotos, contatos nem localização."]),
    ("Salvar com conta", ["Os botões do Game Center e do Google ainda não funcionam, e nada é enviado a eles. Quando funcionarem, o uso será opcional e esta política mudará antes."]),
    ("Compras, anúncios e outras empresas", ["Esta versão não vende nada e não tem anúncios de verdade, ferramentas de análise nem código de outras empresas que receba seus dados. Não vendemos nem compartilhamos dados. Se isso mudar, esta política muda antes."]),
  ]),
  "p_fim": [
    ("Backup do iPhone", ["Se você usa o Backup do iCloud ou faz backup no computador, a cópia pode incluir os dados do jogo. Ela fica na sua conta Apple ou no seu computador, e nós não temos acesso."]),
    ("Por quanto tempo, e como apagar", ["Os dados ficam no aparelho até você apagar. No jogo, use Ajustes e depois Apagar meus dados, ou apague o app. Cópias em backups precisam ser apagadas onde estiverem."]),
    ("Quando você escreve para nós", ["Se você mandar um e-mail, recebemos seu endereço e o que você escrever. Usamos só para responder e resolver o assunto. Para apagar a conversa, é só pedir pelo mesmo e-mail."]),
    ("Este site", ["Este site não usa cookies nem ferramentas de análise. Ele fica hospedado no GitHub Pages, e o GitHub registra o endereço IP de quem visita, por segurança."]),
    ("Crianças", ["O jogo não pede nome, idade, foto, contato nem localização, e não tem conversa entre jogadores. Responsáveis podem escrever para nós com qualquer dúvida."]),
    ("Seus direitos e mudanças", ["Você pode perguntar sobre seus dados ou pedir que sejam apagados pelo e-mail abaixo. Quando esta política mudar, a versão nova fica nesta página, com a data no topo."]),
  ],
  "contato": "Contato", "uso": f"O uso dos jogos segue o <a href=\"{EULA}\">contrato padrão da Apple para apps</a>.",
},
"en": {
  "jogos": "Games", "suporte": "Support", "priv": "Privacy", "pula": "Skip to content", "idioma": "Language",
  "titulo": "Bolim Games: games for iPhone", "desc": "Cotton Rush and TidyGO!, the Bolim Games titles for iPhone. Support and privacy policy.",
  "abre": "Two games for iPhone: one full of sweets, one full of mess.",
  "breve": "Coming soon for iPhone.",
  "cr": "Tilo found a pink thread and wants to know where it ends. Swap the sweets, match three alike and clear a path through 1,000 levels in 100 chapters.",
  "tg": "There are things scattered all over the place. Find the pieces that go together, fill the boxes and tidy every room, from the garage to the pool.",
  "alt_cr": ["Sugar lighthouse map near level 500", "Level 60 board with sweets and ice", "Blackberry caves map near level 55"],
  "alt_tg": ["Garage level with tools and paint scattered around", "Pool level with floats and towels scattered around", "Kitchen level with pans and fruit scattered around", "Café level with bread and crockery scattered around"],
  "tilo": "Tilo, the Cotton Rush mouse, wearing a green scarf",
  "ajuda_h": "Need a hand?", "ajuda_p": "Stuck, lost your progress or have an idea? Write to us.",
  "ver_sup": "Go to support",
  "marcas": "iPhone and App Store are trademarks of Apple Inc., registered in the U.S. and other countries and regions. Bolim Games is not affiliated with Apple.",
  "direitos": "© 2026 Bolim Games. All rights reserved.",
  "sup_h": "Support", "sup_p": "Contact Bolim Games by email for problems, questions, suggestions or requests about your data.",
  "sup_diz": "To help us help you faster, tell us:", "sup_l": ["which game it is;", "your iPhone model and iOS version;", "the level and what happened, with a screenshot if you can."],
  "assunto": "Bolim Games support",
  "faq_cr": [
    ("Where is my progress saved?", "On your iPhone. Cotton Rush has no account and no cloud of its own: if you delete the game, your progress goes with it. An iPhone backup may keep a copy."),
    ("How do I delete my data?", "In the game, open Settings and tap Delete my data. Deleting the app also removes everything from the device."),
    ("I bought coins and they didn't arrive. What now?", f"Close and reopen the game while online. If that doesn't work, write to us. Charges and refunds are handled by Apple at <a href=\"{REEMBOLSO}\">reportaproblem.apple.com</a>."),
    ("How do I turn off sound, vibration or animations?", "In Settings you can turn off sound effects, music and vibration, and reduce animations."),
  ],
  "faq_tg": [
    ("Where is my progress saved?", "On your iPhone. TidyGO! has no account: if you delete the game, your finished levels go with it. An iPhone backup may keep a copy."),
    ("How do I delete my data?", "In the game, open Settings and tap Delete my data. Deleting the app also removes everything from the device."),
    ("I can't find the last piece. What can I do?", "Zoom in with two fingers and look behind larger objects, or tap the magnifying glass."),
    ("How do I change the language?", "In Settings, tap Language. The game is available in Portuguese and English."),
  ],
  "pol": "Privacy policy", "data": "Updated December 24, 2026.",
  "p_cr": ("Cotton Rush has no sign-up, does not track you and does not collect your personal data. What you do in the game stays on your iPhone.", [
    ("What stays on the device", ["Levels, stars, coins, lives, items, your chosen avatar and settings. They are used only so the game can continue where you left off.", "iOS may also give the game technical reports about crashes and performance. They are kept on the device and are not sent to us."]),
    ("Purchases", ["Coin purchases are made through the App Store. Apple handles the payment, and we do not receive your card, name or address. The game receives only the purchase confirmation from Apple, and we see App Store sales reports.", "<a href=\"https://www.apple.com/legal/privacy/\">Apple's privacy policy</a> also applies."]),
    ("Notifications", ["If you turn on the full lives notice, your iPhone schedules and shows the message itself. Nothing goes through a server. You can turn it off in Settings, in the game or on the iPhone."]),
    ("Ads and other companies", ["This version has no ads, no analytics tools and no third-party code that receives your data. We do not sell or share data. If that changes, this policy will change first."]),
  ]),
  "p_tg": ("TidyGO! has no sign-up, does not track you and does not collect your personal data. What you do in the game stays on your iPhone.", [
    ("What stays on the device", ["Your current game, finished levels and settings, so the game can continue where you left off. The game also counts some in-game actions for each level. None of this is sent to us."]),
    ("Permissions", ["The game does not ask for access to the camera, microphone, photos, contacts or location."]),
    ("Saving with an account", ["The Game Center and Google buttons do not work yet, and nothing is sent to them. When they do, using them will be optional and this policy will change first."]),
    ("Purchases, ads and other companies", ["This version sells nothing and has no real ads, no analytics tools and no third-party code that receives your data. We do not sell or share data. If that changes, this policy will change first."]),
  ]),
  "p_fim": [
    ("iPhone backup", ["If you use iCloud Backup or back up to a computer, the copy may include the game's data. It stays in your Apple account or on your computer, and we have no access to it."]),
    ("How long, and how to delete", ["Data stays on the device until you delete it. In the game, use Settings, then Delete my data, or delete the app. Copies in backups must be deleted where they are stored."]),
    ("When you write to us", ["If you send us an email, we receive your address and what you write. We use it only to reply and sort out the matter. To have the conversation deleted, just ask at the same address."]),
    ("This website", ["This website uses no cookies or analytics tools. It is hosted on GitHub Pages, and GitHub logs visitors' IP addresses for security."]),
    ("Children", ["The game does not ask for name, age, photo, contacts or location, and players cannot chat. Parents and guardians can write to us with any question."]),
    ("Your rights and changes", ["You can ask about your data or request its deletion at the email below. When this policy changes, the new version will be on this page, with the date at the top."]),
  ],
  "contato": "Contact", "uso": f"Use of the games is covered by <a href=\"{EULA}\">Apple's standard app agreement</a>.",
},
"es": {
  "jogos": "Juegos", "suporte": "Soporte", "priv": "Privacidad", "pula": "Ir al contenido", "idioma": "Idioma",
  "titulo": "Bolim Games: juegos para iPhone", "desc": "Cotton Rush y TidyGO!, los juegos de Bolim Games para iPhone. Soporte y política de privacidad.",
  "abre": "Dos juegos para iPhone: uno lleno de dulces, otro lleno de desorden.",
  "breve": "Muy pronto para iPhone.",
  "cr": "Tilo encontró un hilo rosa y quiere saber dónde termina. Cambia los dulces de lugar, junta tres iguales y ábrete camino por 1.000 niveles en 100 capítulos.",
  "tg": "Hay cosas tiradas por toda la casa. Encuentra las piezas que van juntas, llena las cajas y ordena cada lugar, del garaje a la piscina.",
  "alt_cr": ["Mapa del faro de azúcar, cerca del nivel 500", "Tablero del nivel 60 con dulces y hielo", "Mapa de las grutas de mora, cerca del nivel 55"],
  "alt_tg": ["Nivel del garaje con herramientas y pinturas por todas partes", "Nivel de la piscina con flotadores y toallas por todas partes", "Nivel de la cocina con ollas y frutas por todas partes", "Nivel de la cafetería con panes y vajilla por todas partes"],
  "tilo": "Tilo, el ratoncito de Cotton Rush, con pañuelo verde",
  "ajuda_h": "¿Necesitas ayuda?", "ajuda_p": "¿Se trabó, perdiste el progreso o tienes una idea? Escríbenos.",
  "ver_sup": "Ver el soporte",
  "marcas": "iPhone y App Store son marcas de Apple Inc., registradas en EE. UU. y en otros países y regiones. Bolim Games no está vinculada a Apple.",
  "direitos": "© 2026 Bolim Games. Todos los derechos reservados.",
  "sup_h": "Soporte", "sup_p": "Contacta con Bolim Games por correo para problemas, dudas, sugerencias o solicitudes sobre tus datos.",
  "sup_diz": "Para ayudarte más rápido, cuéntanos:", "sup_l": ["qué juego es;", "el modelo de iPhone y la versión de iOS;", "el nivel y qué pasó, con una captura de pantalla si puedes."],
  "assunto": "Soporte Bolim Games",
  "faq_cr": [
    ("¿Dónde se guarda mi progreso?", "En tu iPhone. Cotton Rush no tiene cuenta ni nube propia: si borras el juego, el progreso se va con él. Una copia de seguridad del iPhone puede guardarlo."),
    ("¿Cómo borro mis datos?", "En el juego, abre Ajustes y toca Borrar mis datos. Borrar la app también elimina todo del dispositivo."),
    ("Compré monedas y no llegaron. ¿Qué hago?", f"Cierra y abre el juego con conexión. Si no se resuelve, escríbenos. El cobro y el reembolso los gestiona Apple en <a href=\"{REEMBOLSO}\">reportaproblem.apple.com</a>."),
    ("¿Cómo apago el sonido, la vibración o las animaciones?", "En Ajustes puedes apagar los efectos, la música y la vibración, y reducir las animaciones."),
  ],
  "faq_tg": [
    ("¿Dónde se guarda mi progreso?", "En tu iPhone. TidyGO! no tiene cuenta: si borras el juego, los niveles terminados se van con él. Una copia de seguridad del iPhone puede guardarlos."),
    ("¿Cómo borro mis datos?", "En el juego, abre Settings y toca Delete my data. Borrar la app también elimina todo del dispositivo."),
    ("No encuentro la última pieza. ¿Qué hago?", "Acerca la escena con dos dedos y busca detrás de los objetos grandes, o toca la lupa."),
    ("¿El juego está en español?", "Todavía no. Por ahora está en portugués e inglés."),
  ],
  "pol": "Política de privacidad", "data": "Actualizada el 24 de diciembre de 2026.",
  "p_cr": ("Cotton Rush no tiene registro, no te rastrea y no recopila tus datos personales. Lo que haces en el juego se queda en tu iPhone.", [
    ("Lo que queda en el dispositivo", ["Niveles, estrellas, monedas, vidas, objetos, avatar elegido y ajustes. Solo sirven para que el juego siga donde lo dejaste.", "iOS también puede entregar al juego informes técnicos de fallos y rendimiento. Se guardan en el dispositivo y no se nos envían."]),
    ("Compras", ["Las compras de monedas se hacen en la App Store. Apple gestiona el pago, y nosotros no recibimos tu tarjeta, tu nombre ni tu dirección. El juego recibe de Apple solo la confirmación de la compra, y nosotros vemos informes de ventas de la App Store.", "También se aplica la <a href=\"https://www.apple.com/es/legal/privacy/\">política de privacidad de Apple</a>."]),
    ("Avisos", ["Si activas el aviso de vidas llenas, el propio iPhone programa y muestra el mensaje. Nada pasa por un servidor. Puedes desactivarlo en Ajustes, en el juego o en el iPhone."]),
    ("Anuncios y otras empresas", ["Esta versión no tiene anuncios, herramientas de analítica ni código de otras empresas que reciba tus datos. No vendemos ni compartimos datos. Si eso cambia, esta política cambiará antes."]),
  ]),
  "p_tg": ("TidyGO! no tiene registro, no te rastrea y no recopila tus datos personales. Lo que haces en el juego se queda en tu iPhone.", [
    ("Lo que queda en el dispositivo", ["Partida en curso, niveles terminados y ajustes, para que el juego siga donde lo dejaste. El juego también cuenta, por nivel, algunas acciones de la partida. Nada de esto se nos envía."]),
    ("Permisos", ["El juego no pide acceso a la cámara, el micrófono, las fotos, los contactos ni la ubicación."]),
    ("Guardar con una cuenta", ["Los botones de Game Center y de Google todavía no funcionan, y no se les envía nada. Cuando funcionen, su uso será opcional y esta política cambiará antes."]),
    ("Compras, anuncios y otras empresas", ["Esta versión no vende nada y no tiene anuncios reales, herramientas de analítica ni código de otras empresas que reciba tus datos. No vendemos ni compartimos datos. Si eso cambia, esta política cambiará antes."]),
  ]),
  "p_fim": [
    ("Copia de seguridad del iPhone", ["Si usas la copia en iCloud o en un ordenador, puede incluir los datos del juego. Queda en tu cuenta de Apple o en tu ordenador, y nosotros no tenemos acceso."]),
    ("Cuánto tiempo y cómo borrar", ["Los datos quedan en el dispositivo hasta que los borres. En el juego, usa la opción de Ajustes para borrar tus datos, o borra la app. Las copias de seguridad deben borrarse donde estén."]),
    ("Cuando nos escribes", ["Si nos envías un correo, recibimos tu dirección y lo que escribas. Lo usamos solo para responder y resolver el asunto. Para borrar la conversación, pídelo en el mismo correo."]),
    ("Este sitio", ["Este sitio no usa cookies ni herramientas de analítica. Está alojado en GitHub Pages, y GitHub registra la dirección IP de quien lo visita, por seguridad."]),
    ("Niños", ["El juego no pide nombre, edad, foto, contactos ni ubicación, y no hay chat entre jugadores. Los responsables pueden escribirnos con cualquier duda."]),
    ("Tus derechos y cambios", ["Puedes preguntar por tus datos o pedir que se borren en el correo de abajo. Cuando esta política cambie, la nueva versión estará en esta página, con la fecha arriba."]),
  ],
  "contato": "Contacto", "uso": f"El uso de los juegos se rige por el <a href=\"{EULA}\">contrato estándar de Apple para apps</a>.",
}}


def img(r, nome, alt, extra=""):
    w, h = Image.open(os.path.join(AQUI, "img", nome + ".webp")).size
    return f'<img src="{r}img/{nome}.webp" width="{w}" height="{h}" alt="{escape(alt)}" {extra}>'


def mail(t):
    return f'<a class="correio" href="mailto:{MAIL}?subject={t["assunto"].replace(" ", "%20")}">{MAIL}</a>'


def moldura(l, pag, titulo, corpo, r):
    t = T[l]
    pasta = lambda k: r + ("" if k == "pt" else k + "/")
    idi = "".join(f'<a href="{pasta(k)}{pag}.html" lang="{k}" hreflang="{k}" title="{NOME[k]}"{" aria-current=true" if k == l else ""}>{k.upper()}</a>' for k in T)
    alt = "".join(f'<link rel="alternate" hreflang="{k}" href="{pasta(k)}{pag}.html">' for k in T)
    return f"""<!DOCTYPE html>
<html lang="{'pt-BR' if l == 'pt' else l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{titulo}</title>
<meta name="description" content="{escape(t['desc'])}">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="{r}img/cr-icone.webp" type="image/webp">
{alt}
<link rel="stylesheet" href="{r}estilo.css">
</head>
<body>
<a class="pula" href="#conteudo">{t['pula']}</a>
<header class="topo">
<a class="marca" href="index.html">Bolim Games</a>
<a class="ir so-largo" href="index.html#jogos">{t['jogos']}</a>
<a class="ir" href="suporte.html">{t['suporte']}</a>
<nav class="idiomas" aria-label="{t['idioma']}">{idi}</nav>
</header>
<main id="conteudo">
{corpo}
</main>
<footer>
<a href="suporte.html">{t['suporte']}</a>
<a href="privacidade-cotton-rush.html">{t['priv']}: Cotton Rush</a>
<a href="privacidade-tidygo.html">{t['priv']}: TidyGO!</a>
<small>{t['direitos']} {t['marcas']}</small>
</footer>
</body>
</html>
"""


def inicio(l, r):
    t = T[l]
    coisas = ""
    for n, x, y, w, g, mx, my in COISAS:
        cel = f"--mx:{mx}%;--my:{my}%;" if mx else ""
        coisas += img(r, "o-" + n, "", f'class="coisa{"" if mx else " so-largo"}" draggable="false" style="--x:{x}%;--y:{y}%;--w:{w};--r:{g}deg;{cel}"') + "\n"
    tl = "pt" if l == "pt" else "en"  # o TidyGO! ainda não tem espanhol
    telas = lambda ns, alts: "".join(f"<li>{img(r, n, a, 'loading=lazy decoding=async')}</li>" for n, a in zip(ns, alts))
    atalhos = lambda p: f'<div class="atalhos"><a class="botao" href="suporte.html#{p}">{t["suporte"]}</a><a class="botao claro" href="privacidade-{p}.html">{t["priv"]}</a></div>'
    return f"""<section class="abre">
{coisas}<div class="texto"><h1>Bolim<br>Games</h1><p>{t['abre']}</p></div>
</section>
<section class="jogo cr" id="jogos">
<div class="dentro">
<div class="fala">
<h2>{img(r, 'cr-logo', 'Cotton Rush')}</h2>
<p>{t['cr']}</p>
<p class="breve">{t['breve']}</p>
{atalhos('cotton-rush')}
{img(r, 'cr-tilo', t['tilo'], 'class="tilo" loading="lazy"')}
</div>
<ul class="telas">{telas([f'cr-{k}-{l}' for k in ('003', '071', '002')], t['alt_cr'])}</ul>
</div>
</section>
<section class="jogo tg" id="tidygo">
<div class="fala">
<h2>{img(r, 'tg-logo', 'TidyGO!')}</h2>
<p>{t['tg']}</p>
<p class="breve">{t['breve']}</p>
{atalhos('tidygo')}
</div>
<ul class="telas">{telas([f'tg-{k}-{tl}' for k in ('garagem', 'piscina', 'cozinha', 'cafeteria')], t['alt_tg'])}</ul>
</section>
<section class="ajuda">
<h2>{t['ajuda_h']}</h2>
<div><p>{t['ajuda_p']}</p>{mail(t)}<div class="atalhos" style="--fundo:var(--verde)"><a class="botao" href="suporte.html">{t['ver_sup']}</a></div></div>
</section>
<script src="{r}brinquedos.js" defer></script>"""


def suporte(l, r):
    t = T[l]
    faq = lambda q: "".join(f"<details><summary>{a}</summary><p>{b}</p></details>" for a, b in q)
    return f"""<article class="pagina">
<h1>{t['sup_h']}</h1>
<p class="resumo">{t['sup_p']}</p>
{mail(t)}
<p>{t['sup_diz']}</p><ul>{''.join(f'<li>{i}</li>' for i in t['sup_l'])}</ul>
<h2 class="jogo-ajuda" id="cotton-rush">{img(r, 'cr-icone', '')}Cotton Rush</h2>{faq(t['faq_cr'])}
<h2 class="jogo-ajuda" id="tidygo">{img(r, 'tg-icone', '')}TidyGO!</h2>{faq(t['faq_tg'])}
<h2>{t['priv']}</h2>
<p><a href="privacidade-cotton-rush.html">{t['pol']}: Cotton Rush</a></p><p><a href="privacidade-tidygo.html">{t['pol']}: TidyGO!</a></p>
<p>{t['uso']}</p>
</article>"""


def privacidade(l, r, chave, icone, nome):
    t = T[l]
    resumo, partes = t[chave]
    corpo = "".join(f"<h2>{h}</h2>" + "".join(f"<p>{p}</p>" for p in ps) for h, ps in partes + t["p_fim"])
    return f"""<article class="pagina">
{img(r, icone, '', 'class="icone"')}
<h1>{t['pol']}: {nome}</h1>
<p class="data">{t['data']}</p>
<p class="resumo">{resumo}</p>
{corpo}
<h2>{t['contato']}</h2><p>Bolim Games</p>{mail(t)}
</article>"""


assert all(T[l].keys() == T["pt"].keys() for l in T), "falta texto em algum idioma"
for l in T:
    r = "" if l == "pt" else "../"
    os.makedirs(os.path.join(AQUI, "" if l == "pt" else l), exist_ok=True)
    t = T[l]
    paginas = {
        "index": (t["titulo"], inicio(l, r)),
        "suporte": (f"{t['sup_h']} | Bolim Games", suporte(l, r)),
        "privacidade-cotton-rush": (f"{t['pol']}: Cotton Rush | Bolim Games", privacidade(l, r, "p_cr", "cr-icone", "Cotton Rush")),
        "privacidade-tidygo": (f"{t['pol']}: TidyGO! | Bolim Games", privacidade(l, r, "p_tg", "tg-icone", "TidyGO!")),
    }
    for n in PAG:
        with open(os.path.join(AQUI, "" if l == "pt" else l, n + ".html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(moldura(l, n, paginas[n][0], paginas[n][1], r))
print("12 páginas prontas")
