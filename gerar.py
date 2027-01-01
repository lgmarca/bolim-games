# © 2026 Bolim Games. Monta as 15 páginas (pt na raiz, en/ e es/). Uso: python -I gerar.py
# Os textos ficam só aqui; o movimento da página inicial fica em movimento.js, doces.js e inicio.css. Depois de mudar um texto, rodar e conferir no navegador.
import os
import re
from html import escape
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
MAIL = "canalbolim@gmail.com"
PAG = ["index", "suporte", "privacidade-cotton-rush", "privacidade-tidygo", "privacidade-koi-blast"]
NOME = {"pt": "Português", "en": "English", "es": "Español"}
EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"
REEMBOLSO = "https://reportaproblem.apple.com"
REEMBOLSO_PLAY = "https://support.google.com/googleplay/answer/15574897"
GOOGLE_DADOS = "https://policies.google.com/technologies/partner-sites?hl="
GOOGLE_PRAZOS = "https://policies.google.com/technologies/retention?hl="

# objeto: x%, y%, largura (vw), giro, e posição no celular (None = só na tela larga)
COISAS = [
    ("algodao", 5, 12, 5.6, -8, 15, 8), ("pato", 12, 30, 5.4, 6, 50, 9), ("coracao", 12, 66, 4.6, -10, None, None),
    ("foguete", 95, 12, 4.2, 14, 83, 16), ("bola", 88, 30, 5.6, 0, 80, 77), ("laco", 95, 47, 4.4, 12, None, None),
    ("raposa", 5, 49, 5.8, -4, 15, 80), ("suspiro", 18, 81, 4.6, 8, 9, 63), ("livro", 33, 86, 5.4, -6, 40, 91),
    ("gomo", 49, 82, 4.4, 10, 62, 79), ("chaleira", 64, 87, 5.4, 4, None, None), ("morango", 80, 80, 4.4, 12, 91, 63),
    ("bota", 88, 64, 4.8, 8, None, None), ("rosquinha", 91, 86, 5.2, -12, None, None), ("amora", 5, 88, 4.2, -6, None, None),
]

# Trilha do fio rosa medida na arte do mapa: posição de 0 a 1 na largura, a cada 50 px de altura.
FIO = "[0.421,0.3941,0.3626,0.3602,0.3656,0.3716,0.3963,0.4248,0.4807,0.5153,0.5429,0.549,0.5599,0.5618,0.5417,0.5185,0.4786,0.4627,0.4541,0.4476,0.4387,0.4426,0.4685,0.4906,0.5146,0.5222,0.5409,0.536,0.5251,0.5187,0.5159,0.5159,0.5126,0.5077,0.4973,0.4873,0.4765,0.4732,0.4699,0.4736,0.4888,0.5058,0.5383,0.5614,0.5926,0.6084,0.6197,0.6172,0.601,0.5803,0.5486,0.5255,0.4968,0.4864,0.4797,0.4831,0.4955,0.5058,0.524,0.5366,0.5487,0.5489,0.5493,0.5471,0.5411,0.5381,0.5284,0.5188,0.5064,0.4961,0.4726,0.4533,0.4286,0.4172,0.4057,0.4044,0.4229,0.4449,0.4891,0.5213,0.5644,0.5886,0.6095,0.6119,0.5963,0.5795,0.5487,0.5268,0.501,0.4912,0.4899,0.4956,0.5147,0.5308,0.557,0.5721,0.5918,0.6021,0.6126,0.6166,0.624,0.6281,0.6319,0.6345,0.6341,0.631,0.6299,0.6264,0.6209,0.6174,0.6013,0.5837,0.549,0.5134,0.446,0.3996,0.3277,0.2867,0.2521,0.2341,0.2682,0.3117,0.3853,0.4384,0.5174,0.573,0.6023,0.5877,0.5558]"

T = {
"pt": {
  "jogos": "Jogos", "suporte": "Suporte", "priv": "Privacidade", "pula": "Ir para o conteúdo", "idioma": "Idioma",
  "titulo": "Bolim Games: jogos para celular", "desc": "Cotton Rush, TidyGO! e Koi Blast!, os jogos da Bolim Games para celular. Suporte e política de privacidade.",
  "abre": "Três jogos de celular: um cheio de doces, um cheio de bagunça e um cheio de carpas.",
  "breve": "Em breve para iPhone.",
  "cr": "Tilo achou um fio cor-de-rosa e quer saber onde ele termina. Troque os doces de lugar, junte três iguais e abra caminho.",
  "siga": ["Siga o", "fio rosa"],
  "vez_h": "Sua vez",
  "vez_p": "Arraste um doce para o lado e junte três iguais.",
  "pontos": "pontos",
  "fases": "fases em 100 capítulos",
  "caixas": ["Bolas", "Frutas", "Sapatos"],
  "alt_tab": "Tabuleiro de doces para jogar. Use as setas para andar, Enter para pegar um doce e uma seta para trocar.",
  "tg": "Tem coisa espalhada pela casa toda. Ache as peças que combinam, encha as caixas e deixe cada lugar em ordem, da garagem à piscina.",
  "alt_cr": ["Mapa do Farol de Açúcar, perto da fase 500", "Tabuleiro da fase 60 com doces e gelos", "Mapa das Grutas de Amora, perto da fase 55"],
  "alt_tg": ["Fase da Garagem com ferramentas e tintas espalhadas", "Fase da Piscina com boias e toalhas espalhadas", "Fase da Cozinha com panelas e frutas espalhadas", "Fase da Cafeteria com pães e louças espalhados"],
  "tilo": "Tilo, o ratinho do Cotton Rush, de lenço verde",
  "ajuda_h": "Precisa de ajuda?", "ajuda_p": "Travou, perdeu progresso ou tem uma ideia? Escreva para a gente.",
  "ver_sup": "Ver o suporte",
  "marcas": "iPhone e App Store são marcas da Apple Inc., registradas nos EUA e em outros países e regiões. Android e Google Play são marcas da Google LLC. A Bolim Games não tem ligação com a Apple nem com o Google.",
  "direitos": "© 2026 Bolim Games. Todos os direitos reservados.",
  "sup_h": "Suporte", "sup_p": "Fale com a Bolim Games por e-mail. Serve para problema, dúvida, sugestão ou pedido sobre seus dados.",
  "sup_diz": "Para ajudar mais rápido, conte no e-mail:", "sup_l": ["qual é o jogo;", "o modelo do celular e a versão do sistema;", "a fase e o que aconteceu, com uma captura da tela se puder."],
  "assunto": "Suporte Bolim Games",
  "faq_cr": [
    ("Onde fica salvo o meu progresso?", "No seu iPhone. O Cotton Rush não tem conta nem nuvem própria: se você apagar o jogo, o progresso vai junto. Um backup do iPhone pode guardar uma cópia."),
    ("Como apago meus dados?", "No jogo, abra Ajustes e toque em Apagar meus dados. Apagar o app também remove tudo do aparelho."),
    ("Comprei moedas e elas não chegaram. E agora?", f"Feche e abra o jogo com internet. Se não resolver, escreva para nós. A cobrança e o reembolso são feitos pela Apple, em <a href=\"{REEMBOLSO}\">reportaproblem.apple.com</a>."),
    ("Como desligo som, vibração ou animações?", "Em Ajustes você desliga os efeitos, a música e a vibração, e reduz as animações."),
  ],
  "faq_tg": [
    ("Onde fica salvo o meu progresso?", "No seu celular. O TidyGO! não tem conta: se você apagar o jogo, as fases concluídas vão junto. Um backup do aparelho pode guardar uma cópia."),
    ("Como apago meus dados?", "No jogo, abra Ajustes e toque em Apagar meus dados. Apagar o app também remove tudo do aparelho."),
    ("Não acho a última peça. O que faço?", "Aproxime a cena com dois dedos e procure atrás de objetos maiores, ou toque na lupa."),
    ("Como mudo o idioma?", "Em Ajustes, toque em Idioma. O jogo tem português e inglês."),
  ],
  "pol": "Política de privacidade", "data": "Atualizada em 1º de janeiro de 2027.",
  "p_cr": ("O Cotton Rush não tem cadastro, não rastreia você e não coleta seus dados pessoais. O que você faz no jogo fica no seu aparelho.", [
    ("O que fica no aparelho", ["Fases, estrelas, moedas, vidas, itens, avatar escolhido e ajustes. Servem só para o jogo continuar de onde você parou.", "O iOS também pode entregar ao jogo relatórios técnicos de travamento e desempenho. Eles ficam guardados no aparelho e não são enviados para nós."]),
    ("Compras", ["As compras de moedas são feitas pela App Store. A Apple cuida do pagamento, e nós não recebemos seu cartão, seu nome nem seu endereço. O jogo recebe da Apple só a confirmação da compra, e nós vemos relatórios de vendas da App Store.", "Vale também a <a href=\"https://www.apple.com/br/legal/privacy/\">política de privacidade da Apple</a>."]),
    ("Avisos", ["Se você ligar o aviso de vidas cheias, o próprio iPhone agenda e mostra a mensagem. Nada passa por um servidor. Você desliga em Ajustes, no jogo ou no iPhone."]),
    ("Anúncios e outras empresas", ["Esta versão não tem anúncios, ferramentas de análise nem código de outras empresas que receba seus dados. Não vendemos nem compartilhamos dados. Se isso mudar, esta política muda antes."]),
    ("No Android", ["A versão para Android está em teste. Ela guarda só as fases, as estrelas e as derrotas, não vende nada e não manda avisos. A única permissão que usa é a de vibrar.", "Se o backup do Google estiver ligado no aparelho, a cópia pode incluir o seu progresso. Ela fica na sua conta Google, e nós não temos acesso."]),
  ]),
  "p_tg": ("O TidyGO! é grátis e mostra anúncios do Google. Não pede cadastro, e o seu progresso fica no seu aparelho. A Bolim Games não recebe seus dados de jogo.", [
    ("O que fica no aparelho", ["Partida em andamento, estrelas e melhor tempo de cada fase, e ajustes, para o jogo continuar de onde você parou. Nada disso é enviado para nós."]),
    ("Permissões", ["O jogo não pede acesso a câmera, microfone, fotos, contatos nem localização."]),
    ("Anúncios", ["Quem mostra os anúncios é o Google AdMob. Para mostrar e medir os anúncios e evitar fraude, o Google recebe dados do aparelho: endereço IP (que indica a região aproximada), identificadores do aparelho, o que acontece com o anúncio, uso do app, falhas e desempenho. O Google pode compartilhar esses dados com empresas que participam dos anúncios. Nós não recebemos esses dados com o seu nome."]),
    ("Suas escolhas sobre anúncios", ["No iPhone, o jogo não pede para rastrear você em outros apps. No Android, você pode apagar ou trocar o identificador de publicidade nos ajustes do aparelho. Onde a lei pede, o jogo pergunta antes, e você muda a escolha em Ajustes, Escolhas de anúncio. Veja também a política do Google: <a href=\"https://policies.google.com/privacy\">https://policies.google.com/privacy</a>"]),
    ("Vídeos com prêmio e compras", ["Os vídeos com prêmio são opcionais e só passam quando você pede. A única compra é a de remover os anúncios, e é opcional. Quem cobra é a loja de apps do seu aparelho; nós não recebemos seu nome nem os dados do cartão."]),
    ("Salvar com conta", ["Os botões do Game Center e do Google ainda não funcionam, e nada é enviado a eles. Quando funcionarem, o uso será opcional e esta política mudará antes."]),
    ("Backup do aparelho", ["Se você faz backup do aparelho, a cópia pode incluir os dados do jogo. Ela fica na sua conta ou no seu computador, e nós não temos acesso."]),
    ("Por quanto tempo, e como apagar", ["Os dados do jogo ficam guardados até você apagar. Use Ajustes e depois Apagar meus dados: apaga do aparelho e da conta em que ele salvou. Se você só apagar o app, a cópia na sua conta continua lá. Cópias em backups precisam ser apagadas onde estiverem. A escolha sobre anúncios continua valendo, e os dados que o Google recebeu seguem os prazos da política dele. A permissão dada ao jogo no Google também pode ser retirada na sua conta Google."]),
    ("Quando você escreve para nós", ["Se você mandar um e-mail, recebemos seu endereço e o que você escrever. Usamos só para responder e resolver o assunto. Para apagar a conversa, é só pedir pelo mesmo e-mail."]),
    ("Este site", ["Este site não usa cookies nem ferramentas de análise. Se você ligar ou parar o movimento da página inicial, só essa escolha fica guardada no seu navegador. Ele fica hospedado na Cloudflare, com uma cópia no GitHub Pages. Essas empresas recebem o endereço IP de quem visita, para entregar as páginas e por segurança."]),
    ("Crianças", ["O jogo não pede nome, idade, foto, contato nem localização, e não tem conversa entre jogadores. Pedimos ao Google só anúncios próprios para todas as idades. Responsáveis podem escrever para nós com qualquer dúvida."]),
    ("Seus direitos e mudanças", ["Você pode perguntar sobre seus dados ou pedir que sejam apagados pelo e-mail abaixo. Quando esta política mudar, a versão nova fica nesta página, com a data no topo."]),
  ]),
  "p_fim": [
    ("Backup do iPhone", ["Se você usa o Backup do iCloud ou faz backup no computador, a cópia pode incluir os dados do jogo. Ela fica na sua conta Apple ou no seu computador, e nós não temos acesso."]),
    ("Por quanto tempo, e como apagar", ["Os dados ficam no aparelho até você apagar. No jogo, use Ajustes e depois Apagar meus dados, ou apague o app. Cópias em backups precisam ser apagadas onde estiverem."]),
    ("Quando você escreve para nós", ["Se você mandar um e-mail, recebemos seu endereço e o que você escrever. Usamos só para responder e resolver o assunto. Para apagar a conversa, é só pedir pelo mesmo e-mail."]),
    ("Este site", ["Este site não usa cookies nem ferramentas de análise. Se você ligar ou parar o movimento da página inicial, só essa escolha fica guardada no seu navegador. Ele fica hospedado na Cloudflare, com uma cópia no GitHub Pages. Essas empresas recebem o endereço IP de quem visita, para entregar as páginas e por segurança."]),
    ("Crianças", ["O jogo não pede nome, idade, foto, contato nem localização, e não tem conversa entre jogadores. Responsáveis podem escrever para nós com qualquer dúvida."]),
    ("Seus direitos e mudanças", ["Você pode perguntar sobre seus dados ou pedir que sejam apagados pelo e-mail abaixo. Quando esta política mudar, a versão nova fica nesta página, com a data no topo."]),
  ],
  "contato": "Contato", "uso": f"No iPhone, o uso dos jogos segue o <a href=\"{EULA}\">contrato padrão da Apple para apps</a>.",
},
"en": {
  "jogos": "Games", "suporte": "Support", "priv": "Privacy", "pula": "Skip to content", "idioma": "Language",
  "titulo": "Bolim Games: mobile games", "desc": "Cotton Rush, TidyGO! and Koi Blast!, the Bolim Games titles for phones. Support and privacy policy.",
  "abre": "Three mobile games: one full of sweets, one full of mess and one full of koi.",
  "breve": "Coming soon for iPhone.",
  "cr": "Tilo found a pink thread and wants to know where it ends. Swap the sweets, match three alike and clear a path.",
  "siga": ["Follow the", "pink thread"],
  "vez_h": "Your turn",
  "vez_p": "Drag a sweet sideways or up and down to match three.",
  "pontos": "points",
  "fases": "levels in 100 chapters",
  "caixas": ["Balls", "Fruit", "Shoes"],
  "alt_tab": "Playable sweets board. Use the arrow keys to move, Enter to pick up a sweet and an arrow to swap it.",
  "tg": "There are things scattered all over the place. Find the pieces that go together, fill the boxes and tidy every room, from the garage to the pool.",
  "alt_cr": ["Sugar lighthouse map near level 500", "Level 60 board with sweets and ice", "Blackberry caves map near level 55"],
  "alt_tg": ["Garage level with tools and paint scattered around", "Pool level with floats and towels scattered around", "Kitchen level with pans and fruit scattered around", "Café level with bread and crockery scattered around"],
  "tilo": "Tilo, the Cotton Rush mouse, wearing a green scarf",
  "ajuda_h": "Need a hand?", "ajuda_p": "Stuck, lost your progress or have an idea? Write to us.",
  "ver_sup": "Go to support",
  "marcas": "iPhone and App Store are trademarks of Apple Inc., registered in the U.S. and other countries and regions. Android and Google Play are trademarks of Google LLC. Bolim Games is not affiliated with Apple or Google.",
  "direitos": "© 2026 Bolim Games. All rights reserved.",
  "sup_h": "Support", "sup_p": "Contact Bolim Games by email for problems, questions, suggestions or requests about your data.",
  "sup_diz": "To help us help you faster, tell us:", "sup_l": ["which game it is;", "your phone model and system version;", "the level and what happened, with a screenshot if you can."],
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
  "pol": "Privacy policy", "data": "Updated January 1, 2027.",
  "p_cr": ("Cotton Rush has no sign-up, does not track you and does not collect your personal data. What you do in the game stays on your device.", [
    ("What stays on the device", ["Levels, stars, coins, lives, items, your chosen avatar and settings. They are used only so the game can continue where you left off.", "iOS may also give the game technical reports about crashes and performance. They are kept on the device and are not sent to us."]),
    ("Purchases", ["Coin purchases are made through the App Store. Apple handles the payment, and we do not receive your card, name or address. The game receives only the purchase confirmation from Apple, and we see App Store sales reports.", "<a href=\"https://www.apple.com/legal/privacy/\">Apple's privacy policy</a> also applies."]),
    ("Notifications", ["If you turn on the full lives notice, your iPhone schedules and shows the message itself. Nothing goes through a server. You can turn it off in Settings, in the game or on the iPhone."]),
    ("Ads and other companies", ["This version has no ads, no analytics tools and no third-party code that receives your data. We do not sell or share data. If that changes, this policy will change first."]),
    ("On Android", ["The Android version is in testing. It keeps only your levels, stars and losses, sells nothing and sends no notifications. The only permission it uses is vibration.", "If Google backup is turned on, the copy may include your progress. It stays in your Google account, and we have no access to it."]),
  ]),
  "p_tg": ("TidyGO! is free and shows ads from Google. There is no sign-up, and your progress stays on your device. Bolim Games does not receive your game data.", [
    ("What stays on the device", ["Your current game, the stars and best time for each level, and your settings, so the game can continue where you left off. None of this is sent to us."]),
    ("Permissions", ["The game does not ask for access to the camera, microphone, photos, contacts or location."]),
    ("Ads", ["Ads are shown by Google AdMob. To show and measure ads and prevent fraud, Google receives device data: the IP address (which shows your approximate region), device identifiers, what happens with the ad, app use, crashes and performance. Google may share this data with companies that take part in the ads. We do not receive this data with your name."]),
    ("Your ad choices", ["On iPhone, the game does not ask to track you in other apps. On Android, you can delete or reset the advertising ID in the device settings. Where the law requires it, the game asks first, and you can change your choice in Settings, Ad choices. See also Google's policy: <a href=\"https://policies.google.com/privacy\">https://policies.google.com/privacy</a>"]),
    ("Reward videos and purchases", ["Reward videos are optional and only play when you ask for them. The only purchase removes the ads, and it is optional. Your device's app store handles the payment; we do not receive your name or card details."]),
    ("Saving with an account", ["The Game Center and Google buttons do not work yet, and nothing is sent to them. When they do, using them will be optional and this policy will change first."]),
    ("Device backup", ["If you back up your device, the copy may include the game's data. It stays in your account or on your computer, and we have no access to it."]),
    ("How long, and how to delete", ["Game data is kept until you delete it. Use Settings, then Delete my data: it deletes from the device and from the account it saved to. If you only delete the app, the copy in your account stays there. Copies in backups must be deleted where they are stored. Your ad choice still applies, and data Google received follows the periods in its policy. You can also remove the game's access in your Google account."]),
    ("When you write to us", ["If you send us an email, we receive your address and what you write. We use it only to reply and sort out the matter. To have the conversation deleted, just ask at the same address."]),
    ("This website", ["This website uses no cookies or analytics tools. If you turn motion on or off on the home page, only that choice is saved in your browser. It is hosted on Cloudflare, with a copy on GitHub Pages. These companies receive visitors' IP addresses to deliver the pages and for security."]),
    ("Children", ["The game does not ask for name, age, photo, contacts or location, and players cannot chat. We ask Google only for ads suitable for all ages. Parents and guardians can write to us with any question."]),
    ("Your rights and changes", ["You can ask about your data or request its deletion at the email below. When this policy changes, the new version will be on this page, with the date at the top."]),
  ]),
  "p_fim": [
    ("iPhone backup", ["If you use iCloud Backup or back up to a computer, the copy may include the game's data. It stays in your Apple account or on your computer, and we have no access to it."]),
    ("How long, and how to delete", ["Data stays on the device until you delete it. In the game, use Settings, then Delete my data, or delete the app. Copies in backups must be deleted where they are stored."]),
    ("When you write to us", ["If you send us an email, we receive your address and what you write. We use it only to reply and sort out the matter. To have the conversation deleted, just ask at the same address."]),
    ("This website", ["This website uses no cookies or analytics tools. If you turn motion on or off on the home page, only that choice is saved in your browser. It is hosted on Cloudflare, with a copy on GitHub Pages. These companies receive visitors' IP addresses to deliver the pages and for security."]),
    ("Children", ["The game does not ask for name, age, photo, contacts or location, and players cannot chat. Parents and guardians can write to us with any question."]),
    ("Your rights and changes", ["You can ask about your data or request its deletion at the email below. When this policy changes, the new version will be on this page, with the date at the top."]),
  ],
  "contato": "Contact", "uso": f"On iPhone, use of the games is covered by <a href=\"{EULA}\">Apple's standard app agreement</a>.",
},
"es": {
  "jogos": "Juegos", "suporte": "Soporte", "priv": "Privacidad", "pula": "Ir al contenido", "idioma": "Idioma",
  "titulo": "Bolim Games: juegos para celular", "desc": "Cotton Rush, TidyGO! y Koi Blast!, los juegos de Bolim Games para celular. Soporte y política de privacidad.",
  "abre": "Tres juegos para celular: uno lleno de dulces, uno lleno de desorden y uno lleno de carpas.",
  "breve": "Muy pronto para iPhone.",
  "cr": "Tilo encontró un hilo rosa y quiere saber dónde termina. Cambia los dulces de lugar, junta tres iguales y ábrete camino.",
  "siga": ["Sigue el", "hilo rosa"],
  "vez_h": "Te toca",
  "vez_p": "Arrastra un dulce hacia un lado y junta tres iguales.",
  "pontos": "puntos",
  "fases": "niveles en 100 capítulos",
  "caixas": ["Pelotas", "Frutas", "Zapatos"],
  "alt_tab": "Tablero de dulces para jugar. Usa las flechas para moverte, Enter para tomar un dulce y una flecha para cambiarlo.",
  "tg": "Hay cosas tiradas por toda la casa. Encuentra las piezas que van juntas, llena las cajas y ordena cada lugar, del garaje a la piscina.",
  "alt_cr": ["Mapa del faro de azúcar, cerca del nivel 500", "Tablero del nivel 60 con dulces y hielo", "Mapa de las grutas de mora, cerca del nivel 55"],
  "alt_tg": ["Nivel del garaje con herramientas y pinturas por todas partes", "Nivel de la piscina con flotadores y toallas por todas partes", "Nivel de la cocina con ollas y frutas por todas partes", "Nivel de la cafetería con panes y vajilla por todas partes"],
  "tilo": "Tilo, el ratoncito de Cotton Rush, con pañuelo verde",
  "ajuda_h": "¿Necesitas ayuda?", "ajuda_p": "¿Se trabó, perdiste el progreso o tienes una idea? Escríbenos.",
  "ver_sup": "Ver el soporte",
  "marcas": "iPhone y App Store son marcas de Apple Inc., registradas en EE. UU. y en otros países y regiones. Android y Google Play son marcas de Google LLC. Bolim Games no está vinculada a Apple ni a Google.",
  "direitos": "© 2026 Bolim Games. Todos los derechos reservados.",
  "sup_h": "Soporte", "sup_p": "Contacta con Bolim Games por correo para problemas, dudas, sugerencias o solicitudes sobre tus datos.",
  "sup_diz": "Para ayudarte más rápido, cuéntanos:", "sup_l": ["qué juego es;", "el modelo del celular y la versión del sistema;", "el nivel y qué pasó, con una captura de pantalla si puedes."],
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
  "pol": "Política de privacidad", "data": "Actualizada el 1 de enero de 2027.",
  "p_cr": ("Cotton Rush no tiene registro, no te rastrea y no recopila tus datos personales. Lo que haces en el juego se queda en tu dispositivo.", [
    ("Lo que queda en el dispositivo", ["Niveles, estrellas, monedas, vidas, objetos, avatar elegido y ajustes. Solo sirven para que el juego siga donde lo dejaste.", "iOS también puede entregar al juego informes técnicos de fallos y rendimiento. Se guardan en el dispositivo y no se nos envían."]),
    ("Compras", ["Las compras de monedas se hacen en la App Store. Apple gestiona el pago, y nosotros no recibimos tu tarjeta, tu nombre ni tu dirección. El juego recibe de Apple solo la confirmación de la compra, y nosotros vemos informes de ventas de la App Store.", "También se aplica la <a href=\"https://www.apple.com/es/legal/privacy/\">política de privacidad de Apple</a>."]),
    ("Avisos", ["Si activas el aviso de vidas llenas, el propio iPhone programa y muestra el mensaje. Nada pasa por un servidor. Puedes desactivarlo en Ajustes, en el juego o en el iPhone."]),
    ("Anuncios y otras empresas", ["Esta versión no tiene anuncios, herramientas de analítica ni código de otras empresas que reciba tus datos. No vendemos ni compartimos datos. Si eso cambia, esta política cambiará antes."]),
    ("En Android", ["La versión para Android está en pruebas. Guarda solo los niveles, las estrellas y las derrotas, no vende nada y no envía avisos. El único permiso que usa es el de vibrar.", "Si la copia de seguridad de Google está activada, puede incluir tu progreso. Queda en tu cuenta de Google, y nosotros no tenemos acceso."]),
  ]),
  "p_tg": ("TidyGO! es gratis y muestra anuncios de Google. No pide registro, y tu progreso se queda en tu dispositivo. Bolim Games no recibe tus datos de juego.", [
    ("Lo que queda en el dispositivo", ["Partida en curso, estrellas y mejor tiempo de cada nivel, y ajustes, para que el juego siga donde lo dejaste. Nada de esto se nos envía."]),
    ("Permisos", ["El juego no pide acceso a la cámara, el micrófono, las fotos, los contactos ni la ubicación."]),
    ("Anuncios", ["Los anuncios los muestra Google AdMob. Para mostrar y medir los anuncios y evitar fraudes, Google recibe datos del dispositivo: la dirección IP (que indica la región aproximada), identificadores del dispositivo, lo que ocurre con el anuncio, uso de la app, fallos y rendimiento. Google puede compartir estos datos con empresas que participan en los anuncios. Nosotros no recibimos estos datos con tu nombre."]),
    ("Tus opciones sobre anuncios", ["En el iPhone, el juego no pide rastrearte en otras apps. En Android, puedes borrar o cambiar el identificador de publicidad en los ajustes del dispositivo. Donde la ley lo exige, el juego pregunta antes, y puedes cambiar tu elección en los ajustes del juego. Consulta también la política de Google: <a href=\"https://policies.google.com/privacy\">https://policies.google.com/privacy</a>"]),
    ("Videos con premio y compras", ["Los videos con premio son opcionales y solo se ven cuando los pides. La única compra es la de quitar los anuncios, y es opcional. Cobra la tienda de apps de tu dispositivo; nosotros no recibimos tu nombre ni los datos de la tarjeta."]),
    ("Guardar con una cuenta", ["Los botones de Game Center y de Google todavía no funcionan, y no se les envía nada. Cuando funcionen, su uso será opcional y esta política cambiará antes."]),
    ("Copia de seguridad del dispositivo", ["Si haces una copia de seguridad del dispositivo, puede incluir los datos del juego. Queda en tu cuenta o en tu ordenador, y nosotros no tenemos acceso."]),
    ("Cuánto tiempo y cómo borrar", ["Los datos del juego se guardan hasta que los borres. En los ajustes del juego, usa la opción de borrar tus datos: los borra del dispositivo y de la cuenta en la que se guardaron. Si solo borras la app, la copia de tu cuenta sigue ahí. Las copias de seguridad deben borrarse donde estén. Tu elección sobre anuncios sigue vigente, y los datos que recibió Google siguen los plazos de su política. También puedes retirar el permiso del juego en tu cuenta de Google."]),
    ("Cuando nos escribes", ["Si nos envías un correo, recibimos tu dirección y lo que escribas. Lo usamos solo para responder y resolver el asunto. Para borrar la conversación, pídelo en el mismo correo."]),
    ("Este sitio", ["Este sitio no usa cookies ni herramientas de analítica. Si activas o paras el movimiento de la página de inicio, solo esa elección se guarda en tu navegador. Está alojado en Cloudflare, con una copia en GitHub Pages. Estas empresas reciben la dirección IP de quien lo visita, para entregar las páginas y por seguridad."]),
    ("Niños", ["El juego no pide nombre, edad, foto, contactos ni ubicación, y no hay chat entre jugadores. Pedimos a Google solo anuncios aptos para todas las edades. Los responsables pueden escribirnos con cualquier duda."]),
    ("Tus derechos y cambios", ["Puedes preguntar por tus datos o pedir que se borren en el correo de abajo. Cuando esta política cambie, la nueva versión estará en esta página, con la fecha arriba."]),
  ]),
  "p_fim": [
    ("Copia de seguridad del iPhone", ["Si usas la copia en iCloud o en un ordenador, puede incluir los datos del juego. Queda en tu cuenta de Apple o en tu ordenador, y nosotros no tenemos acceso."]),
    ("Cuánto tiempo y cómo borrar", ["Los datos quedan en el dispositivo hasta que los borres. En el juego, usa la opción de Ajustes para borrar tus datos, o borra la app. Las copias de seguridad deben borrarse donde estén."]),
    ("Cuando nos escribes", ["Si nos envías un correo, recibimos tu dirección y lo que escribas. Lo usamos solo para responder y resolver el asunto. Para borrar la conversación, pídelo en el mismo correo."]),
    ("Este sitio", ["Este sitio no usa cookies ni herramientas de analítica. Si activas o paras el movimiento de la página de inicio, solo esa elección se guarda en tu navegador. Está alojado en Cloudflare, con una copia en GitHub Pages. Estas empresas reciben la dirección IP de quien lo visita, para entregar las páginas y por seguridad."]),
    ("Niños", ["El juego no pide nombre, edad, foto, contactos ni ubicación, y no hay chat entre jugadores. Los responsables pueden escribirnos con cualquier duda."]),
    ("Tus derechos y cambios", ["Puedes preguntar por tus datos o pedir que se borren en el correo de abajo. Cuando esta política cambie, la nueva versión estará en esta página, con la fecha arriba."]),
  ],
  "contato": "Contacto", "uso": f"En el iPhone, el uso de los juegos se rige por el <a href=\"{EULA}\">contrato estándar de Apple para apps</a>.",
}}


def img(r, nome, alt, extra=""):
    w, h = Image.open(os.path.join(AQUI, "img", nome + ".webp")).size
    return f'<img src="{r}img/{nome}.webp" width="{w}" height="{h}" alt="{escape(alt)}" {extra}>'


def mail(t, jogo=""):
    return f'<a class="correio" href="mailto:{MAIL}?subject={((f"[{jogo}] " if jogo else "") + t["assunto"]).replace(" ", "%20")}">{MAIL}</a>'


def moldura(l, pag, titulo, corpo, r):
    cabeca = CABECA.format(r=r) if pag == "index" else ""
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
<link rel="icon" href="{r}img/bolim-icone.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{r}img/bolim-180.png">
{alt}
<link rel="stylesheet" href="{r}estilo.css">{cabeca}
</head>
<body>
<a class="pula" href="#conteudo">{t['pula']}</a>
<header class="topo">
<a class="marca" href="index.html"><img src="{r}img/bolim-b.svg" width="327" height="282" alt="Bolim Games"></a>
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
<a href="privacidade-koi-blast.html">{t['priv']}: Koi Blast!</a>
<small>{t['direitos']} {t['marcas']}</small>
</footer>
</body>
</html>
"""


# Sempre com movimento (pedido do Lucas, 27/12/2026), mesmo com "reduzir movimento" no aparelho. Sem JavaScript, a página fica parada.
CABECA = """
<link rel="stylesheet" href="{r}inicio.css">
<script>document.documentElement.dataset.mov="on"</script>"""


def onda(cls):
    d = "M0 0H2400V46" + "".join(f"Q{x - 75} {90 if i % 2 else 8} {x - 150} 46" for i, x in enumerate(range(2400, 0, -150))) + "Z"
    return f'<svg class="{cls}" viewBox="0 0 2400 92" preserveAspectRatio="none" aria-hidden="true"><path class="tras" d="{d}"/><path d="{d}"/></svg>'


def logo():
    """Logo da marca com as letras soltas, para a entrada animada. Os traços saem do arquivo original, sem retoque."""
    with open(os.path.join(AQUI, "img", "bolim.svg"), encoding="utf-8") as f:
        p = [re.sub(r' id="\w+"', "", x) for x in re.findall(r"<path.*?/>", f.read())]
    assert len(p) == 11, "logo diferente do esperado"
    letras = [p[0], p[1], p[2], p[3] + p[4], *p[5:]]  # o ponto laranja anda junto com o i
    g = [f'<g class="letra" style="--i:{i}">{x}</g>' for i, x in enumerate(letras)]
    linha = lambda y, h, x: f'<svg y="{y}" width="1034" height="{h}" viewBox="0 {y} 1034 {h}">{"".join(x)}</svg>'
    return f'<svg viewBox="0 0 1034 488" aria-hidden="true">{linha(-60, 432, g[:5])}{linha(376, 124, g[5:])}</svg>'


def inicio(l, r):
    t = T[l]
    coisas = ""
    for n, x, y, w, g, mx, my in COISAS:
        cel = f"--mx:{mx}%;--my:{my}%;" if mx else ""
        coisas += img(r, "o-" + n, "", f'class="coisa{"" if mx else " so-largo"}" draggable="false" style="--x:{x}%;--y:{y}%;--r:{g}deg;{cel}"') + "\n"
    corda = '<path class="corda" d="M0 46H4000"/><path class="volta" d="M0 46H4000"/>'
    mapa = "".join(img(r, f"mapa-{k}", "", f'srcset="{r}img/mapa-{k}-720.webp 720w, {r}img/mapa-{k}.webp 1179w" sizes="100vw" decoding="async"') for k in range(3))
    chuva = "".join(img(r, "p-" + n, "", f'data-k="{k}" style="left:{x}%;width:{w}vmin;{f"filter:blur({b}px)" if b else ""}"') for n, x, w, k, b in (("coracao", 6, 16, 1, 0), ("gomo", 82, 26, 1.6, 3), ("suspiro", 24, 13, .9, 0), ("laco", 90, 17, 1.1, 0), ("amora", -6, 30, 1.8, 4), ("caramelo", 70, 13, .9, 0), ("coracao", 86, 22, 1.4, 2)))
    pecas = "".join(img(r, "p-" + n, "") for n in ("coracao", "gomo", "suspiro", "amora", "laco", "caramelo"))
    # 10 peças por caixa: 7 modelos e 3 repetidos, alternando as caixas. Ficam de fora os que já aparecem na abertura.
    tipos = (("bola", (1, 2, 3, 4, 5, 7, 8)), ("fruta", (1, 2, 3, 4, 5, 6, 7)), ("sapato", (1, 2, 3, 4, 6, 7, 8)))
    itens = "".join(img(r, f"t-{n}-{m[k % 7]}", "", f'class="item" data-c="{c}"') for k in range(10) for c, (n, m) in enumerate(tipos))
    caixa = img(r, "t-caixa", "")
    tl = "pt" if l == "pt" else "en"  # o TidyGO! ainda não tem espanhol
    telas = lambda ns, alts: "".join(f"<li>{img(r, n, a, 'loading=lazy decoding=async')}</li>" for n, a in zip(ns, alts))
    atalhos = lambda p: f'<div class="atalhos"><a class="botao" href="suporte.html#{p}">{t["suporte"]}</a><a class="botao claro" href="privacidade-{p}.html">{t["priv"]}</a></div>'
    return f"""<section class="abre">
<div><h1 aria-label="Bolim Games">{logo()}</h1><p>{t['abre']}</p></div>
{coisas}<svg class="fio-chao" aria-hidden="true">{corda}</svg>
</section>
<section class="cena cr">
<span class="ancora" id="jogos"></span>
<div class="palco">
<div class="frase" aria-hidden="true"><span>{t['siga'][0]}</span><span>{t['siga'][1]}</span></div>
<div class="mundo"><div class="mapa" data-fio="{FIO}">{mapa}{img(r, 'cr-tilo', t['tilo'], 'class="anda"')}</div><div class="chuva" aria-hidden="true">{chuva}</div></div>
<div class="placa"><h2>{img(r, 'cr-logo', 'Cotton Rush')}</h2><p>{t['cr']}</p><p class="breve">{t['breve']}</p></div>
<div class="placa dir numeros"><b data-conta>{'1,000' if l == 'en' else '1.000'}</b> {t['fases']}</div>
<div class="vez"><h3>{t['vez_h']}</h3><p>{t['vez_p']}</p><p class="pontos"><b>0</b> {t['pontos']}</p></div>
<canvas class="tabuleiro" tabindex="0" role="application" aria-label="{t['alt_tab']}"></canvas>
<div class="pecas" aria-hidden="true">{pecas}</div>
</div>
</section>
<section class="leque cr">
<ul>{telas([f'cr-{k}-{l}' for k in ('003', '071', '002')], t['alt_cr'])}</ul>
{atalhos('cotton-rush')}
</section>
<section class="cena tg">
<span class="ancora" id="tidygo"></span>
<div class="palco">
<div class="caixas tras" aria-hidden="true">{f'<div class="atras">{caixa}</div>' * 3}</div>
<div class="fim"><h2>{img(r, 'tg-logo', 'TidyGO!')}</h2><p>{t['tg']}</p><p class="breve">{t['breve']}</p></div>
<div aria-hidden="true">{itens}</div>
<div class="caixas frente" aria-hidden="true">{''.join(f'<div class="caixa">{caixa}<p>{n}<b>0/10</b></p></div>' for n in t['caixas'])}</div>
<canvas class="festa" aria-hidden="true"></canvas>
</div>
</section>
<section class="fita tg">
<ul>{telas([f'tg-{k}-{tl}' for k in ('garagem', 'piscina', 'cozinha', 'cafeteria')], t['alt_tg'])}</ul>
{atalhos('tidygo')}
</section>
<section class="cena kb" data-r="{r}">
<span class="ancora" id="koi-blast"></span>
<div class="palco">
<canvas class="lago" tabindex="0" role="application" aria-label="{t['alt_lago']}"></canvas>
<p class="espera" aria-hidden="true">{t['espera']}</p>
<div class="nome"><h2>{img(r, 'kb-logo', 'Koi Blast!')}</h2><p>{t['kb']}</p><p class="breve">{t['breve_kb']}</p></div>
<div class="passeio">{''.join(f'<b aria-hidden="true">{n}</b>' for n in t['lagos'])}<p>{t['lagos_p']}</p></div>
<div class="vez"><h3>{t['vez_h']}</h3><p>{t['vez_kb']}</p><p class="pontos"><b>0</b> {t['lotus']}</p></div>
</div>
{onda('beira')}
</section>
<section class="telas-kb kb">
{onda('beira')}
<ul>{telas([f'kb-{k}-{l}' for k in ('bambu', 'cerejeiras', 'outono', 'colecao')], t['alt_kb'])}</ul>
{atalhos('koi-blast')}
</section>
<section class="ajuda">
<h2>{t['ajuda_h']}</h2>
<p>{t['ajuda_p']}</p>
<svg class="fio-fim" viewBox="0 0 740 190" aria-hidden="true"><defs><mask id="revela"><path class="traco" pathLength="1" d="{FIM}" fill="none" stroke="#fff" stroke-width="22"/></mask></defs><g mask="url(#revela)"><path class="corda" d="{FIM}"/><path class="volta" d="{FIM}"/></g></svg>
{mail(t)}
<div class="atalhos" style="--fundo:var(--verde)"><a class="botao" href="suporte.html">{t['ver_sup']}</a></div>
</section>
<script src="{r}doces.js" defer onerror="document.documentElement.dataset.mov='off'"></script>
<script src="{r}koi-lago.js" defer></script>
<script src="{r}koi.js" defer></script>
<script src="{r}movimento.js" defer onerror="document.documentElement.dataset.mov='off'"></script>"""


# O fio dá uma laçada e termina no e-mail.
FIM = "M-20 60C130 10 250 150 370 110S470 0 400 20S330 170 480 150S690 40 700 90S560 180 370 178"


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
<h2 class="jogo-ajuda" id="koi-blast">{img(r, 'kb-icone', '')}Koi Blast!</h2>{faq(t['faq_kb'])}
<h2>{t['priv']}</h2>
<p><a href="privacidade-cotton-rush.html">{t['pol']}: Cotton Rush</a></p><p><a href="privacidade-tidygo.html">{t['pol']}: TidyGO!</a></p><p><a href="privacidade-koi-blast.html">{t['pol']}: Koi Blast!</a></p>
<p>{t['uso']}</p>
</article>"""


def privacidade(l, r, chave, icone, nome):
    t = T[l]
    resumo, partes = t[chave]
    corpo = "".join(f"<h2>{h}</h2>" + "".join(f"<p>{p}</p>" for p in ps) for h, ps in partes + ([] if chave == "p_tg" else t["p_fim"]))
    if chave == "p_kb":   # o botão tem outro nome neste jogo
        for de, para in (("Apagar meus dados", "Apagar meu progresso"), ("Delete my data", "Erase my progress"),
                         ("Backup do iPhone", "Backup do aparelho"), ("iPhone backup", "Device backup"), ("Copia de seguridad del iPhone", "Copia de seguridad del dispositivo"),
                         ("Se você usa o Backup do iCloud ou faz backup no computador,", "Se você usa o Backup do iCloud, o backup do Google ou faz backup no computador,"), ("na sua conta Apple ou", "na sua conta Apple, na sua conta Google ou"),
                         ("If you use iCloud Backup or back up", "If you use iCloud Backup, Google backup or back up"), ("in your Apple account or", "in your Apple account, in your Google account or"),
                         ("Si usas la copia en iCloud o en un ordenador,", "Si usas la copia en iCloud, la de Google o en un ordenador,"), ("en tu cuenta de Apple o", "en tu cuenta de Apple, en tu cuenta de Google o"),
                         ("O jogo não pede nome,", "O jogo não é direcionado a crianças. Ele não pede nome,"), ("The game does not ask for name,", "The game is not directed at children. It does not ask for name,"), ("El juego no pide nombre,", "El juego no está dirigido a niños. No pide nombre,"),
                         ("Os dados ficam no aparelho até você apagar.", "Seu progresso fica no aparelho até você apagar."), ("Data stays on the device until you delete it.", "Your progress stays on the device until you delete it."),
                         ("Los datos quedan en el dispositivo hasta que los borres.", "Tu progreso queda en el dispositivo hasta que lo borres."), ("usa la opción de Ajustes para borrar tus datos,", "usa Ajustes y luego Borrar mi progreso,")):
            corpo = corpo.replace(de, para)
    return f"""<article class="pagina">
{img(r, icone, '', 'class="icone"')}
<h1>{t['pol']}: {nome}</h1>
<p class="data">{t.get('data_' + chave[2:], t['data'])}</p>
<p class="resumo">{resumo}</p>
{corpo}
<h2>{t['contato']}</h2><p>Bolim Games</p>{mail(t, nome)}
</article>"""


# Koi Blast!: textos dos três idiomas
KB = {
"pt": {
  "data_cr": 'Atualizada em 1º de janeiro de 2027.',
  "breve_kb": 'Em breve para iPhone e Android.',
  "data_kb": 'Atualizada em 1º de janeiro de 2027.',
  "espera": 'Espere a hora certa…',
  "lagos": ['Cerejeiras', 'Lago do Outono', 'Noite de Vaga-lumes'],
  "lagos_p": '120 fases em seis lagos',
  "vez_kb": 'Toque numa carpa com a frente livre. Três da mesma família abrem o lótus.',
  "lotus": 'lótus',
  "alt_lago": 'Lago com carpas para jogar. Use as setas para escolher uma carpa e Enter para disparar.',
  "kb": 'As carpas nadam soltas e nunca param. Espere a hora certa, toque e veja cada uma disparar até a flor da sua família.',
  "alt_kb": ['Lago no bambuzal com carpas de várias cores', 'Lago das cerejeiras com carpas escondidas no fundo', 'Lago de outono com carpas dormindo sob folhas', 'Coleção com as carpas que moram no lago'],
  "faq_kb": [('Onde fica salvo o meu progresso?', 'No seu celular. O Koi Blast! não tem conta: se você apagar o jogo, as fases e as carpas vão junto. Um backup do aparelho pode guardar uma cópia.'), ('Como apago meus dados?', 'No jogo, abra Ajustes e toque em Apagar meu progresso. Apagar o app também remove tudo do aparelho.'), ('Preciso ver anúncio para ganhar?', 'Não. Toda fase pode ser vencida sem ajuda. Os vídeos são opcionais e dão uma ajuda extra ou deixam continuar a partida.'), ('Comprei e os anúncios continuam. E agora?', f'Com internet, abra Ajustes, Remover anúncios e Restaurar compra, na mesma conta da loja em que você comprou. Se não resolver, escreva para nós. A cobrança é feita pela loja. Para pedir reembolso: no Android, <a href="{REEMBOLSO_PLAY}">Google Play</a>; no iPhone, <a href="{REEMBOLSO}">reportaproblem.apple.com</a>.'), ('Como mudo o idioma?', 'Em Ajustes, escolha português, inglês ou espanhol.')],
  "p_kb": ('O Koi Blast! não tem cadastro e não pede nome, idade, foto, contato nem localização. Seu progresso fica no seu celular. O jogo é grátis e mostra anúncios do Google.', [('O que fica no aparelho', ['Fases, estrelas, carpas da coleção, partida em andamento e ajustes. Nada disso é enviado para nós.']), ('Anúncios', ['O jogo mostra anúncios do Google (AdMob): uma faixa durante a fase, um anúncio de tela cheia entre algumas fases e vídeos que você escolhe ver. Onde a lei pede, o jogo pergunta antes, e você muda a escolha em Ajustes.', f'Para mostrar e medir anúncios, fazer análises e evitar fraude, o Google recebe dados do aparelho: endereço IP (que indica a região aproximada), identificadores, como o ID de publicidade e o App Set ID do Android, interações com o jogo e com os anúncios, e dados de falhas e desempenho. O Google e os parceiros de anúncio dele também podem usar cookies ou web beacons. Veja <a href="{GOOGLE_DADOS}pt-BR">como o Google usa esses dados</a>.', 'No Android, você pode redefinir ou excluir o ID de publicidade nas configurações do aparelho, em Privacidade e depois Anúncios. O caminho pode mudar conforme o modelo.', 'Os anúncios são limitados aos indicados para todas as idades.']), ('Segurança e prazo dos dados de anúncio', [f'Não temos servidor que receba dados do jogo. No Android, os dados que o serviço de anúncios envia ao Google vão criptografados (TLS). O Google os guarda <a href="{GOOGLE_PRAZOS}pt-BR">pelos prazos dele</a>. Apagar o progresso ou o jogo não apaga o que o Google já recebeu.']), ('Compras', ['Uma compra única e opcional, feita pela loja do aparelho, tira os anúncios. Os dados do pagamento ficam com a loja e nós não os recebemos. O jogo guarda no aparelho só a informação de que os anúncios foram removidos.']), ('Permissões', ['O jogo não pede acesso a câmera, microfone, fotos, contatos nem localização.'])]),
},
"en": {
  "data_cr": 'Updated January 1, 2027.',
  "breve_kb": 'Coming soon for iPhone and Android.',
  "data_kb": 'Updated January 1, 2027.',
  "espera": 'Wait for it…',
  "lagos": ['Cherry Blossoms', 'Autumn Pond', 'Firefly Night'],
  "lagos_p": '120 levels across six ponds',
  "vez_kb": 'Tap a koi with a clear path ahead. Three of a family open the lotus.',
  "lotus": 'lotus',
  "alt_lago": 'Playable koi pond. Use the arrow keys to choose a koi and Enter to send it.',
  "kb": "The koi swim free and never stop. Wait for the right moment, tap, and watch each one dash to its family's flower.",
  "alt_kb": ['Bamboo pond with koi of many colours', 'Cherry blossom pond with koi hidden in the deep', 'Autumn pond with koi asleep under lily pads', 'Collection of the koi living in the pond'],
  "faq_kb": [('Where is my progress saved?', 'On your phone. Koi Blast! has no account: if you delete the game, your levels and koi go with it. A device backup may keep a copy.'), ('How do I delete my data?', 'In the game, open Settings and tap Erase my progress. Deleting the app also removes everything from the device.'), ('Do I have to watch ads to win?', 'No. Every level can be won without help. Videos are optional: they give extra help or let you continue a round.'), ('I bought ad removal and still see ads. What now?', f'While online, open Settings, Remove ads and Restore purchase, using the same store account you bought with. If that does not work, write to us. The store handles the charge. To ask for a refund: on Android, <a href="{REEMBOLSO_PLAY}">Google Play</a>; on iPhone, <a href="{REEMBOLSO}">reportaproblem.apple.com</a>.'), ('How do I change the language?', 'In Settings, choose Portuguese, English or Spanish.')],
  "p_kb": ('Koi Blast! has no sign-up and does not ask for your name, age, photos, contacts or location. Your progress stays on your phone. The game is free and shows Google ads.', [('What stays on the device', ['Levels, stars, koi in your collection, the round in progress and settings. None of it is sent to us.']), ('Ads', ['The game shows Google ads (AdMob): a banner during levels, a full-screen ad between some levels and videos you choose to watch. Where the law requires it, the game asks first, and you can change your choice in Settings.', f'To show and measure ads, run analytics and prevent fraud, Google receives device data: IP address (which indicates your approximate region), identifiers, such as the Android advertising ID and App Set ID, interactions with the game and the ads, and crash and performance data. Google and its ad partners may also use cookies or web beacons. See <a href="{GOOGLE_DADOS}en">how Google uses this data</a>.', 'On Android, you can reset or delete the advertising ID in the device settings, under Privacy, then Ads. The path may vary by model.', 'Ads are limited to those suitable for all ages.']), ('Security and retention of ad data', [f'We have no server that receives game data. On Android, the data the ad service sends to Google is encrypted in transit (TLS). Google keeps it for <a href="{GOOGLE_PRAZOS}en">its own retention periods</a>. Erasing your progress or deleting the game does not delete what Google has already received.']), ('Purchases', ["A single optional purchase, made through your device's store, removes the ads. Payment details stay with the store and we do not receive them. The game keeps on the device only the fact that ads were removed."]), ('Permissions', ['The game does not ask for access to the camera, microphone, photos, contacts or location.'])]),
},
"es": {
  "data_cr": 'Actualizada el 1 de enero de 2027.',
  "breve_kb": 'Muy pronto para iPhone y Android.',
  "data_kb": 'Actualizada el 1 de enero de 2027.',
  "espera": 'Espera el momento…',
  "lagos": ['Cerezos', 'Estanque de Otoño', 'Noche de Luciérnagas'],
  "lagos_p": '120 niveles en seis estanques',
  "vez_kb": 'Toca una carpa con el camino libre. Tres de la misma familia abren el loto.',
  "lotus": 'lotos',
  "alt_lago": 'Estanque de carpas para jugar. Usa las flechas para elegir una carpa y Enter para lanzarla.',
  "kb": 'Las carpas nadan sueltas y nunca paran. Espera el momento justo, toca y mira cómo cada una sale disparada hacia la flor de su familia.',
  "alt_kb": ['Estanque de bambú con carpas de varios colores', 'Estanque de cerezos con carpas escondidas en el fondo', 'Estanque de otoño con carpas dormidas bajo hojas', 'Colección de las carpas que viven en el estanque'],
  "faq_kb": [('¿Dónde se guarda mi progreso?', 'En tu celular. Koi Blast! no tiene cuenta: si borras el juego, los niveles y las carpas se van con él. Una copia de seguridad del dispositivo puede guardar una copia.'), ('¿Cómo borro mis datos?', 'En el juego, abre Ajustes y toca Borrar mi progreso. Borrar la app también elimina todo del dispositivo.'), ('¿Tengo que ver anuncios para ganar?', 'No. Todos los niveles se pueden ganar sin ayuda. Los videos son opcionales: dan ayuda extra o dejan continuar la partida.'), ('Compré y siguen los anuncios. ¿Qué hago?', f'Con conexión, abre Ajustes, Quitar anuncios y Restaurar compra, con la misma cuenta de la tienda con la que compraste. Si no se resuelve, escríbenos. El cobro lo hace la tienda. Para pedir un reembolso: en Android, <a href="{REEMBOLSO_PLAY}">Google Play</a>; en iPhone, <a href="{REEMBOLSO}">reportaproblem.apple.com</a>.'), ('¿Cómo cambio el idioma?', 'En Ajustes, elige portugués, inglés o español.')],
  "p_kb": ('Koi Blast! no tiene registro y no pide nombre, edad, fotos, contactos ni ubicación. Tu progreso se queda en tu celular. El juego es gratis y muestra anuncios de Google.', [('Qué se queda en el dispositivo', ['Niveles, estrellas, carpas de la colección, la partida en curso y los ajustes. Nada de eso se nos envía.']), ('Anuncios', ['El juego muestra anuncios de Google (AdMob): una franja durante el nivel, un anuncio a pantalla completa entre algunos niveles y videos que tú eliges ver. Donde la ley lo exige, el juego pregunta antes, y puedes cambiar tu elección en Ajustes.', f'Para mostrar y medir anuncios, hacer análisis y evitar fraudes, Google recibe datos del dispositivo: dirección IP (que indica la región aproximada), identificadores, como el ID de publicidad y el App Set ID de Android, interacciones con el juego y con los anuncios, y datos de fallos y rendimiento. Google y sus socios publicitarios también pueden usar cookies o web beacons. Mira <a href="{GOOGLE_DADOS}es">cómo usa Google estos datos</a>.', 'En Android, puedes restablecer o eliminar el ID de publicidad en la configuración del dispositivo, en Privacidad y luego Anuncios. La ruta puede variar según el modelo.', 'Los anuncios se limitan a los aptos para todas las edades.']), ('Seguridad y plazo de los datos de anuncios', [f'No tenemos ningún servidor que reciba datos del juego. En Android, los datos que el servicio de anuncios envía a Google van cifrados (TLS). Google los conserva según <a href="{GOOGLE_PRAZOS}es">sus propios plazos</a>. Borrar tu progreso o el juego no borra lo que Google ya recibió.']), ('Compras', ['Una compra única y opcional, hecha en la tienda del dispositivo, quita los anuncios. Los datos de pago quedan en la tienda y nosotros no los recibimos. El juego guarda en el dispositivo solo el dato de que los anuncios se quitaron.']), ('Permisos', ['El juego no pide acceso a la cámara, el micrófono, las fotos, los contactos ni la ubicación.'])]),
},
}
for l in T: T[l].update(KB[l])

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
        "privacidade-koi-blast": (f"{t['pol']}: Koi Blast! | Bolim Games", privacidade(l, r, "p_kb", "kb-icone", "Koi Blast!")),
    }
    for n in PAG:
        with open(os.path.join(AQUI, "" if l == "pt" else l, n + ".html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(moldura(l, n, paginas[n][0], paginas[n][1], r))
print("15 páginas prontas")
