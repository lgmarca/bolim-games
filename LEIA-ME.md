# Site da Bolim Games

Página dos jogos, suporte e políticas de privacidade, em português (raiz), inglês (`en/`) e espanhol (`es/`).

- No ar: https://bolimgames.bolim.workers.dev (Cloudflare) e https://lgmarca.github.io/bolim-games/ (GitHub). **Não desligar o do GitHub:** jogos já instalados abrem a política por ele.
- Publicar: `git push` atualiza o do GitHub; depois, nesta pasta, `npx wrangler@4.177.0 deploy` atualiza o da Cloudflare. Fazer sempre os dois.
- Ver: duplo clique em `index.html`.
- Mudar texto: editar `gerar.py` e rodar `python -I gerar.py` (precisa do Pillow). Não editar os `.html` direto: são refeitos.
- Movimento da página inicial: `movimento.js` (cenas), `doces.js` (tabuleiro) e `inicio.css`. Conferir a regra do tabuleiro: `node teste_doces.js`.
- Cena do Koi Blast!: `koi.js` (roda, passeio e lago de jogar), `koi-lago.js` e `koi-arte.js` (gerados por `python monta_lago.py` a partir do jogo). Conferir: `node teste_koi.cjs`. A arte (459 KB) só desce quando a pessoa chega perto.
- Marca: `img/bolim.svg` (abertura), `img/bolim-b.svg` (topo) e `img/bolim-icone.svg` (aba) vêm de `lgmarca/bolim-marca` (manual lá). Logo com 144 px ou mais, B com 24 px ou mais, e respiro do tamanho do ponto laranja; nunca digitar o nome no lugar dele.
- A página inicial abre sempre com movimento, mesmo em aparelho com "reduzir movimento" (pedido do Lucas, 27/12/2026). Parada, só sem JavaScript.
- A política aqui e a que está dentro de cada jogo têm de dizer a mesma coisa.
- Endereços para o App Store Connect: `suporte.html` (Support URL) e `privacidade-cotton-rush.html` , `privacidade-tidygo.html` ou `privacidade-koi-blast.html` (Privacy Policy URL).
- Quando um jogo sair na loja, trocar "Em breve para iPhone" pelo selo oficial da Apple com o link.

© 2026 Bolim Games. Todos os direitos reservados. Fonte Inter sob a SIL Open Font License (`fonte/Inter-OFL.txt`).

Neste PC, publicar com o login separado (o `~\.wrangler` está em outra conta): `cmd /c "set USERPROFILE=%USERPROFILE%\.cf-canalbolim&& npx wrangler@4.177.0 deploy"` (conta canalbolim@gmail.com).

Regra (regra do Lucas, 01/01/2027): cópia mais atual no OneDrive e versão no GitHub. Ao terminar: commit, push e `& "$env:OneDriveConsumer\Projetos\15_Bolim Games\salvar-copia.ps1" site`.
