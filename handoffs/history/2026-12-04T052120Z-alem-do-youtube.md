# Handoff — 2026-12-04 — Autoridade 2027 vai além do YouTube (guia 0.2.0) e 2ª leva de vídeos

## Projeto e escopo
Kit autoridade2027, raiz `~/projetos/autoridade2027` (público inematds/autoridade2027, guia https://inematds.github.io/autoridade2027/guia/). O Nei pediu: (1) acrescentar duas opções, redes sociais com chamada para canal e site (carrossel de dicas com imagem final dos canais; site próprio como casa, independente das plataformas, como o inema.club) e a evolução com avatar e automação pelos kits do INEMA (yt-pubx, yt-pub-x3, inemaccbot, promoavatar3), "começa simples, mas tem que começar"; (2) "não é focar só no YT, mas um projeto maior"; (3) "com esta visão atualize o guia, e crie mais vídeos explicativo e viral e publique nos canais". Os vídeos ficam em `~/projetos/explicavideos/textos/autoridade2027b*`.

## Objetivo atual
Guia: feito. Vídeos: 2 produções (lives1 e lives3, 16:9 + 9:16) rodando; pronto = os 4 MP4 conferidos e na fila do x3, com `PUBLICADO.md` em cada saída; depois, embed no `#video` do guia quando sair o link.

## Estado aceito
- [confirmed] Seção "Além do YouTube" (`#alem`, degraus 0 casa / 1 chamada / 2 carrossel / 3 avatar + caixa dos 5 kits com aviso de técnica e custo), hero e "Em uma frase" ajustados, FAQ do site, "kit não promete" reconciliado — `guia/index.html`, `guia/en/index.html`, `guia/es/index.html` — evidência: commit 8bbeed6, 1ea6eb8, 24c60ca (push feito, origin/main = 24c60ca)
- [confirmed] Pedidos 7 (chamada para canal e site, aceita "ainda não tenho") e 8 (carrossel de dicas, cola a chamada) — `PROMPTS.md` — evidência: commit 1ea6eb8
- [confirmed] README PT/EN/ES com passos 9 a 12 e parágrafo do "além do YouTube"; `VERSION` 0.2.0 — evidência: commit 8bbeed6
- [confirmed] Revisor independente: rodada 1 reprovou (nota 7), rodada 2 aprovou (nota 8), sugestões aplicadas — evidência: arquivo: ~/projetos/wifi/revisor-falhas.md
- [confirmed] Cadeias dos vídeos ligadas no systemd às 02:18 de 04/12 e vigias registrados (msgs 2206 e 2207 no v3) — evidência: arquivo: ~/projetos/explicavideos/textos/autoridade2027b-lives1/cadeia.log

## Proposto / tentado, não confirmado
- [?] Resultado das cadeias (ficha → avatar HeyGen → visual → entrega no x3) — conferir a última linha de cada `cadeia.log`
- [?] Data de saída na fila do x3: o lives1 tinha 137 itens na frente em 03/12 (previsão ~30/12)

## Decisões
- O kit deixa de ser só sobre YouTube: as redes chamam, o YouTube explica, o site guarda tudo; o avatar/Jarvis é dito como visão do INEMA, não como fato.
- Degrau 1 (chamada, só texto) é por onde se começa; o site pode vir junto ou depois; o carrossel sai do pedido 8 sem kit nenhum.
- Os kits do INEMA aparecem com a ressalva: pedem técnica e usam serviços que podem cobrar (HeyGen para o avatar; computador ou servidor e bot de Telegram para o inemaccbot).
- O `autoridade.py` não mudou (continua com 15 testes).
- Vídeos pelo mesmo caminho da 1ª leva (roda.sh do explicavideos, entrega com `X3_FILA=1`): canal do x3 = fila do x3.

## Não fazer (restrições e travas)
- Não inventar caso, cliente, número nem conta travada; sem promessa de renda — fonte: `CLAUDE.md`
- Sem youtuber, curso ou mentoria de terceiros — fonte: `CLAUDE.md`
- Não rodar o tradutor direto em `guia/` nem o `monta-guia.py`: retraduzir numa cópia e enxertar só as seções mudadas — fonte: `CLAUDE.md` (Lessons)
- Não reenviar avatar ao HeyGen; API do HeyGen só leitura; nunca trocar de plano — fonte: `~/projetos/explicavideos/textos/autoridade2027b-lives1/CONTINUAR.md`
- Nunca `yt-pubx publicar` direto: a publicação vai pela fila do x3 — fonte: mesmo CONTINUAR.md
- Portal e Telegram não foram pedidos — fonte: `~/projetos/explicavideos/textos/autoridade2027b/regras-comuns.md`
- Não mexer nos vigias da 1ª leva (`autoridade2027-l1-link`, `autoridade2027-l3-link`) — dito nesta sessão, gravado no CONTINUAR.md

## Arquivos alterados
- `guia/index.html`, `guia/en/index.html`, `guia/es/index.html` — seção `#alem` e ajustes
- `guia/i18n/en.json`, `guia/i18n/es.json` — cache de tradução atualizado
- `PROMPTS.md` — pedidos 7 e 8; `README.md`, `README.en.md`, `README.es.md` — passos 9 a 12
- `VERSION` (0.2.0); `CLAUDE.md` — descrição nova e 1 Lesson
- Fora do projeto: `~/projetos/explicavideos/textos/autoridade2027b/` (FATOS.md, regras-comuns.md, roda.sh, avatar-fila.sh, telas `tela-guia-*` e `tela-kit-*`), `~/projetos/explicavideos/textos/autoridade2027b-lives1/` e `-lives3/` (pedido.txt, regras.md, CONTINUAR.md) — não commitados no explicavideos

## Memória e regras duráveis tocadas
- `~/projetos/autoridade2027/CLAUDE.md` — Lesson sobre retraduzir o guia numa cópia
- `~/projetos/wifi/revisor-falhas.md` — reprovação nota 7 e aprovação nota 8 (via revisor-nota.py)

## Verificação
- Rodado: `python3 -m unittest discover -s testes` → OK (15)
- Rodado: `python3 ~/projetos/wifi/scripts/traduz-pagina-codex.py check --base guia` → en OK, es OK
- Rodado: playwright em http local (PT/EN/ES, 1366 e 390 px) → rolagem 0, 0 imagens quebradas, sem erro de JS
- Rodado: contagem de tags `<div`/`<li`/`<a ` igual nas três línguas (88/27/32)
- Não rodado: Actions/Pages no ar depois do push — regra de não cutucar deploy; conferir as 3 URLs em 200 se precisar

## Estado em execução
- Processos em segundo plano: `ev-autoridade2027b-l1.service` e `ev-autoridade2027b-l3.service` (systemd --user; parar: `systemctl --user stop <unidade>`), na fase ficha às 02:18
- Vigias continua: `autoridade2027b-lives1` e `autoridade2027b-lives3` (teto 12 h), que abrem sessão nova com o CONTINUAR.md de cada pasta
- Servidores / portas: nenhum (os http.server 8798/8799 foram encerrados)
- Worktrees / branches abertos: nenhum

## Perguntas abertas e adiados
- Aberta: furar a fila do x3 no lives1 e publicar direto, ou esperar a vez? — o lives1 tinha 137 itens na frente
- Aberta: refazer a arte `guia/assets/banner-grade*.jpg` (mostra só os 8 vídeos, sem os degraus novos)? Pôr o guia novo no portal?
- Adiado: PROMPTS.en.md/PROMPTS.es.md (os pedidos só existem em PT; o guia avisa "(in Portuguese)")

## Pela metade
- Vídeos autoridade2027b lives1 e lives3 — parou em: fase ficha (claude -p) às 02:18 — falta: avatar, visual, entrega no x3, conferência e PUBLICADO.md (os vigias fazem), depois o embed no guia quando sair o link

## Próxima ação exata
Ver a última linha de `~/projetos/explicavideos/textos/autoridade2027b-lives1/cadeia.log` e da lives3; se os vigias já rodaram, ler o `CONTINUAR.resultado` de cada pasta. As respostas do Nei sobre fila, banner e portal decidem o resto; publicar direto ou mexer no portal precisa do OK dele.

## Mapa de retomada
- `~/projetos/explicavideos/textos/autoridade2027b-lives1/CONTINUAR.md` — o passo a passo dos vídeos (o lives3 é igual)
- `~/projetos/explicavideos/textos/autoridade2027b/FATOS.md` — fonte única dos vídeos, seção ALÉM DO YOUTUBE
- `guia/index.html` — seção `#alem`
- `PROMPTS.md` — pedidos 7 e 8
- `CLAUDE.md` — regras e Lesson da tradução

## Perguntas-teste
1. Qual é a tarefa atual e o critério de pronto? → 2 vídeos novos (lives1, lives3; 16:9 e 9:16) na fila do x3, com PUBLICADO.md — fonte: ~/projetos/explicavideos/textos/autoridade2027b-lives1/CONTINUAR.md — chave: `x3`
2. Qual foi a última decisão e por quê? → o kit vai além do YouTube (as redes chamam, o YouTube explica, o site guarda), porque o Nei pediu "um projeto maior" — fonte: commit 8bbeed6 — chave: `além do YouTube`
3. O que não pode mudar (restrição do usuário ou trava)? → não rodar o tradutor direto no guia; não reenviar avatar ao HeyGen; não publicar direto, só pela fila do x3 — fonte: `CLAUDE.md` e CONTINUAR.md — chave: `HeyGen` | `x3`
4. O que está pela metade? → as cadeias autoridade2027b-l1/l3, na fase ficha — fonte: ~/projetos/explicavideos/textos/autoridade2027b-lives1/cadeia.log — chave: `autoridade2027b`
5. Qual é a próxima ação, por quê, e ela precisa de aprovação? → conferir os cadeia.log e o CONTINUAR.resultado; publicar direto ou mexer no portal só com o OK do Nei — fonte: só nesta conversa — chave: `cadeia.log`

## Checagem de compartilhamento
- Sem segredos, tokens, cookies, dados pessoais ou endpoints privados: sim


<!-- handoff-estado:inicio -->
## Estado gravado pelo script (não editar)

Gravado por handoff-grava.py no momento do handoff. `--conferir` compara com o projeto agora.

- commit: 24c60ca0619abfa5a21ab79f4077a23299bcd05f · branch: main
- arquivos sujos fora de handoffs/: 0
- `guia/index.html` · sha256:01927e4010b8 · citado
- `guia/en/index.html` · sha256:1c679be388a6 · citado
- `guia/es/index.html` · sha256:3531ea887110 · citado
- `PROMPTS.md` · sha256:b2b68e108cc5 · citado
- `VERSION` · sha256:1f930dd1f133 · citado
- `CLAUDE.md` · sha256:3aa4d20ee784 · citado
- `guia/i18n/en.json` · sha256:93f53088f784 · citado
- `guia/i18n/es.json` · sha256:4a14282750bc · citado
- `README.md` · sha256:18d4349d121d · citado
- `README.en.md` · sha256:fd7251534400 · citado
- `README.es.md` · sha256:22f4c82a3a89 · citado

### Repo do trabalho: /home/nmaldaner/projetos/explicavideos
- commit: c85112704101e2767310fdc93b77a0b10844e694 · branch: main
- arquivos sujos: 548 (lista cortada)
- impressão de todos os sujos: 62bd46516cbe4ca8
- `FALHAS.md` · sha256:7dd83b8b61a2 · sujo
- `README.md` · sha256:d64f318f4ee3 · sujo
- `engine/build_visual_block.py` · sha256:cad49c345580 · sujo
- `examples/1AzRvvF3n5-v2.json` · sha256:2e008191171a · sujo
- `examples/1AzRvvF3n5.json` · sha256:8c5223f53b62 · sujo
- `examples/1DamuwTfJa-v2.json` · sha256:c35c0d100f41 · sujo
- `examples/1DamuwTfJa.json` · sha256:443bb5f65468 · sujo
- `examples/1KXMjGvJ3V-v2.json` · sha256:fea40c513394 · sujo
- `examples/1KXMjGvJ3V.json` · sha256:211be4f9d107 · sujo
- `examples/adeusag-l4s-v2.json` · sha256:d83bd1385676 · sujo
- `examples/adeusag-l4s.json` · sha256:7c6d408e2819 · sujo
- `examples/adeusag-l7-v2.json` · sha256:b489002d482a · sujo
- `examples/adeusag-l7.json` · sha256:8c65dc5b7dd5 · sujo
- `examples/adeusag-l7s-v2.json` · sha256:49122575c235 · sujo
- `examples/adeusag-l7s.json` · sha256:3d0e31a3ada1 · sujo
- `examples/agent-skills-addy-v2.json` · sha256:9ad0204762dc · sujo
- `examples/agent-skills-addy.json` · sha256:5c442c38f282 · sujo
- `examples/agente-so-short3-v2-916.json` · sha256:ea52521fdbd0 · sujo
- `examples/agente-so-short3.json` · sha256:33ccc17e0cf2 · sujo
- `examples/agente-so.json` · sha256:ef6b0e0b903a · sujo
- `examples/agentes-autoaprimoram-v2-916.json` · sha256:2c1923c98eee · sujo
- `examples/agentes-autoaprimoram-v2.json` · sha256:3d4e514cbc17 · sujo
- `examples/agentes-autoaprimoram.json` · sha256:ad131c05ebeb · sujo
- `examples/agentic-app-framework-v2-916.json` · sha256:4aa119ffcdd0 · sujo
- `examples/agentic-app-framework-v2.json` · sha256:139af6d17f17 · sujo
- `examples/agentic-app-framework.json` · sha256:9e2734a970f1 · sujo
- `examples/agentic-app-ideia-v2-916.json` · sha256:86020923fe2c · sujo
- `examples/agentic-app-ideia-v2.json` · sha256:18888b26ac25 · sujo
- `examples/agentic-app-ideia.json` · sha256:2468f5c9a821 · sujo
- `examples/agentic-app-v2.json` · sha256:c99f76d6c8f7 · sujo
- `examples/agentic-app.json` · sha256:94b0e4c2807b · sujo
- `examples/agvideo-andylo-v2-916.json` · sha256:2b4baedaf777 · sujo
- `examples/agvideo-andylo-v2.json` · sha256:00e1745dd05d · sujo
- `examples/agvideo-andylo.json` · sha256:0cda198740d0 · sujo
- `examples/agvideo-basico-v2-916.json` · sha256:da31d996f876 · sujo
- `examples/agvideo-basico-v2.json` · sha256:bf7e85b09cc7 · sujo
- `examples/agvideo-basico.json` · sha256:d3a01f1e3dbe · sujo
- `examples/ai-harness-en-v2.json` · sha256:b09427331b28 · sujo
- `examples/ai-harness-en.json` · sha256:7f55ecd84689 · sujo
- `examples/ai-harness-es-v2.json` · sha256:8c225a40ad85 · sujo
- `examples/ai-harness-es.json` · sha256:c1caae4e3c7e · sujo
- `examples/ai-harness-pro-en-v2.json` · sha256:6044d99333a0 · sujo
- `examples/ai-harness-pro-es-v2.json` · sha256:c46dcd225af0 · sujo
- `examples/ai-harness-pro-v2.json` · sha256:82a0cf7b27ce · sujo
- `examples/ai-harness-v2.json` · sha256:17615e01eecd · sujo
- `examples/ai-harness.json` · sha256:53a388c69613 · sujo
- `examples/ai2027-adiantado-v2-916.json` · sha256:ec73dff41d69 · sujo
- `examples/ai2027-adiantado-v2.json` · sha256:d6c46f3108ed · sujo
- `examples/ai2027-adiantado.json` · sha256:06089649c824 · sujo
- `examples/apagao-sem-gerador-v2-916.json` · sha256:d11be9da34b9 · sujo
- `examples/apagao-sem-gerador-v2.json` · sha256:dcc706677bed · sujo
- `examples/apagao-sem-gerador.json` · sha256:5b759516ea09 · sujo
- `examples/apocalipse-seguranca-v2-916.json` · sha256:a3db2de5e145 · sujo
- `examples/apocalipse-seguranca-v2.json` · sha256:f866ea2cabd2 · sujo
- `examples/apocalipse-seguranca.json` · sha256:53dbaf20c009 · sujo
- `examples/appsc-l3-v2.json` · sha256:9ed09001bbb3 · sujo
- `examples/appsc-l3.json` · sha256:e44b3ccb0d37 · sujo
- `examples/artefatos-claude-app-v2.json` · sha256:d0d7ec55a730 · sujo
- `examples/artefatos-claude-app.json` · sha256:d81466f1f73d · sujo
- `examples/artefatos-claude-short-v2-916.json` · sha256:f3b40f6e1576 · sujo
- `examples/artefatos-claude-short.json` · sha256:8bfd8a3108c6 · sujo
- `examples/artefatos-livres-kit-v2.json` · sha256:33e7361b0b03 · sujo
- `examples/artefatos-livres-kit.json` · sha256:2e95ef2877ba · sujo
- `examples/astra-caixa-preta-v2-916.json` · sha256:25464dede49f · sujo
- `examples/astra-caixa-preta-v2.json` · sha256:cf15c5357aa6 · sujo
- `examples/astra-caixa-preta.json` · sha256:eb4c6efd95d5 · sujo
- `examples/atende-academia-promo-v2.json` · sha256:fead886d2dd7 · sujo
- `examples/atende-academia-promo.json` · sha256:7ff7e4c97848 · sujo
- `examples/atende-fisioterapia-promo-v2.json` · sha256:63b963dcff02 · sujo
- `examples/atende-fisioterapia-promo.json` · sha256:80f787091913 · sujo
- `examples/atende-leads-demo-v2-916.json` · sha256:a175f3e76db7 · sujo
- `examples/atende-leads-demo-v2.json` · sha256:0840bd1c893d · sujo
- `examples/atende-leads-demo.json` · sha256:84b23ed447c1 · sujo
- `examples/atende-leads-promo-v2-916.json` · sha256:c1d04ef36254 · sujo
- `examples/atende-leads-promo-v2.json` · sha256:d9546c0d96b5 · sujo
- `examples/atende-leads-promo.json` · sha256:f7ecd433457e · sujo
- `examples/atende-nutricao-promo-v2.json` · sha256:990e1b2b5929 · sujo
- `examples/atende-nutricao-promo.json` · sha256:d8abd91ee368 · sujo
- `examples/bigtech-boazinhas-v2.json` · sha256:73a6c6fc36a0 · sujo
- `examples/bigtech-boazinhas.json` · sha256:6e725dd88814 · sujo
- `examples/bigtech-paga-b-v2.json` · sha256:65316fd6e7cd · sujo
- `examples/bigtech-paga-v2.json` · sha256:191277923e1e · sujo
- `examples/bigtech-paga.json` · sha256:8ebefd1a9d24 · sujo
- `examples/camada-contexto-v2.json` · sha256:2fdee0374316 · sujo
- `examples/camada-contexto.json` · sha256:d43a6c31b6ae · sujo
- `examples/ccdashboard-reel-v2.json` · sha256:0c5d76cea62d · sujo
- `examples/ccdashboard-reel.json` · sha256:d838b9059038 · sujo
- `examples/cerebro-niveis-v2.json` · sha256:a95ad96a56b5 · sujo
- `examples/cerebro-niveis.json` · sha256:8d4ce7c43df9 · sujo
- `examples/cga-a1-v2.json` · sha256:91e0b46ce07e · sujo
- `examples/cga-a1.json` · sha256:260c4ce04c6a · sujo
- `examples/cga-a2-v2.json` · sha256:6ed4a1b200d6 · sujo
- `examples/cga-a2.json` · sha256:8bf12d77d988 · sujo
- `examples/cga-a3-v2.json` · sha256:c479e734495d · sujo
- `examples/cga-a3.json` · sha256:54b7b58d96fb · sujo
- `examples/cga-a4-v2.json` · sha256:48310a8f7b6e · sujo
- `examples/cga-a4.json` · sha256:1ec38bc6d4dd · sujo
- `examples/cga-a5-v2.json` · sha256:0825ac19fe22 · sujo
- `examples/cga-a5.json` · sha256:9f5a8b2ab6fb · sujo
- `examples/cga-a6-v2.json` · sha256:09358cb46bb0 · sujo
- `examples/cga-a6.json` · sha256:ef4d5bd66ec4 · sujo
- `examples/cga-a7-v2.json` · sha256:6f424c7a63ac · sujo
- `examples/cga-a7.json` · sha256:6e9b4d429bc4 · sujo
- `examples/cga-a8-v2.json` · sha256:588f87836979 · sujo
- `examples/cga-a8.json` · sha256:3a3ff44dfd05 · sujo
- `examples/chatgpt-16-ferramentas-v2-916.json` · sha256:55be535b713c · sujo
- `examples/chatgpt-16-ferramentas-v2.json` · sha256:03761b9b83f6 · sujo
- `examples/chatgpt-16-ferramentas.json` · sha256:93f2a412f3db · sujo
- `examples/cia-hackeada-short-v2-916.json` · sha256:1bf412d9b353 · sujo
- `examples/cia-hackeada-short.json` · sha256:f80d911812d1 · sujo
- `examples/cia-hackeada-v2.json` · sha256:64c2880471cd · sujo
- `examples/cia-hackeada.json` · sha256:f406037d377c · sujo
- `examples/clapp-l4-v2.json` · sha256:aa34fe2cbbc4 · sujo
- `examples/clapp-l4.json` · sha256:449b28f455fb · sujo
- `examples/claude-edita.json` · sha256:3966ab770014 · sujo
- `examples/claude-estudio-video-v2.json` · sha256:afdb9a0f9528 · sujo
- `examples/claude-estudio-video.json` · sha256:7d9da0be39b8 · sujo
- `examples/claude-gemini-l7-v2.json` · sha256:03951eaa03f7 · sujo
- `examples/claude-gemini-l7.json` · sha256:392cb8d47a36 · sujo
- `examples/claude-gemini-short7-v2-916.json` · sha256:44a0cdfcc96b · sujo
- `examples/claude-gemini-short7.json` · sha256:4e6a04d60579 · sujo
- `examples/clone-viral-hypit-v2.json` · sha256:c0dea4fb3de1 · sujo
- `examples/clone-viral-hypit.json` · sha256:2fffc442ec1d · sujo
- `examples/colapso-l1-v2.json` · sha256:0defa7d9d584 · sujo
- `examples/colapso-l1.json` · sha256:4c75a72e596c · sujo
- `examples/colapso-l12-v2.json` · sha256:7afd25482edd · sujo
- `examples/colapso-l12.json` · sha256:150a6570621a · sujo
- `examples/concat-anim-v2-916.json` · sha256:4a5a3aece349 · sujo
- `examples/concat-anim.json` · sha256:53c225fd0fad · sujo
- `examples/concat-viral-916-v2.json` · sha256:6ef93f48af79 · sujo
- `examples/concat-viral-916.json` · sha256:4791c7ce5b26 · sujo
- `examples/consultor-ia-2027-en-v2.json` · sha256:d1053f809fc7 · sujo
- `examples/consultor-ia-2027-en.json` · sha256:2b0c27df929b · sujo
- `examples/consultor-ia-2027-es-v2.json` · sha256:975981b70925 · sujo
- `examples/consultor-ia-2027-es.json` · sha256:0c3d5105d16a · sujo
- `examples/consultoria-ia-caminhos-en-v2.json` · sha256:7872b51291be · sujo
- `examples/consultoria-ia-caminhos-en.json` · sha256:73df53a074b1 · sujo
- `examples/consultoria-ia-caminhos-es-v2.json` · sha256:2ea5d5ef3fc1 · sujo
- `examples/consultoria-ia-caminhos-es.json` · sha256:43e3531e09a2 · sujo
- `examples/consultoria-ia-na-pratica-en-v2.json` · sha256:9a4260a201c9 · sujo
- `examples/consultoria-ia-na-pratica-en.json` · sha256:dbc7168400f7 · sujo
- `examples/consultoria-ia-na-pratica-es-v2.json` · sha256:59ba851b7cdc · sujo
- `examples/consultoria-ia-na-pratica-es.json` · sha256:bf626e47b22c · sujo
- `examples/consultoria-ia-na-pratica-v2.json` · sha256:bf69082e5382 · sujo
- `examples/consultoria-ia-na-pratica.json` · sha256:e2e5b348ae67 · sujo
- `examples/contexto-portatil-v2.json` · sha256:78153674fb68 · sujo
- `examples/contexto-portatil.json` · sha256:8e71552e5c0e · sujo
- `examples/craft-anything-v2-916.json` · sha256:bcec22b2cea3 · sujo
- `examples/craft-anything-v2.json` · sha256:666a5c7a80e2 · sujo
- `examples/craft-anything.json` · sha256:9b853ae8f8b1 · sujo
- `examples/csm-a1-v2.json` · sha256:79f5be7a983a · sujo
- `examples/csm-a1.json` · sha256:6e94ee938289 · sujo
- `examples/csm-a2-v2.json` · sha256:e3a874ce18e4 · sujo
- `examples/csm-a2.json` · sha256:4c238de76063 · sujo
- `examples/csm-a3-v2.json` · sha256:eff2c2d11dea · sujo
- `examples/csm-a3.json` · sha256:683bccf051bd · sujo
- `examples/csm-a4-v2.json` · sha256:808e25435339 · sujo
- `examples/csm-a4.json` · sha256:8b1e8a863de6 · sujo
- `examples/csm-a5-v2.json` · sha256:bec2a40d2068 · sujo
- `examples/csm-a5.json` · sha256:0748302f8bd0 · sujo
- `examples/csm-a6-v2.json` · sha256:b8253af48c0a · sujo
- `examples/csm-a6.json` · sha256:c4a6be50155f · sujo
- `examples/csm-a7-v2.json` · sha256:2434205d6321 · sujo
- `examples/csm-a7.json` · sha256:32d7e2086d43 · sujo
- `examples/csm-visao-v2.json` · sha256:4a19eb7474e6 · sujo
- `examples/csm-visao.json` · sha256:47e22b8195b4 · sujo
- `examples/decisions-jev-en-v2.json` · sha256:8ecb238e4653 · sujo
- `examples/decisions-jev-en.json` · sha256:676529ccb25d · sujo
- `examples/decisions-jev-es-v2.json` · sha256:f193bb3d2c2b · sujo
- `examples/decisions-jev-es.json` · sha256:84c618d6a478 · sujo
- `examples/decisions-jev-v2.json` · sha256:74806bcc1a3c · sujo
- `examples/decisions-jev.json` · sha256:5d3863296f9a · sujo
- `examples/deepseek-ia-hacker-v2-916.json` · sha256:1bd95abe02cd · sujo
- `examples/deepseek-ia-hacker-v2.json` · sha256:485a395b9cab · sujo
- `examples/deepseek-ia-hacker.json` · sha256:215e8d604fe5 · sujo
- `examples/devia62-m1-v2.json` · sha256:95aac03bab69 · sujo
- `examples/devia62-m1.json` · sha256:0fb26b5bad2c · sujo
- `examples/diga-o-que-importa-v2.json` · sha256:3a990601df58 · sujo
- `examples/diga-o-que-importa.json` · sha256:b30efd31b1c1 · sujo
- `examples/diga-v1-v2.json` · sha256:06de6e73d08e · sujo
- `examples/diga-v1.json` · sha256:231e9ddc6b1e · sujo
- `examples/dockag-l4-v2.json` · sha256:b2132999bbdf · sujo
- `examples/dockag-l4.json` · sha256:bfeafed1bc8f · sujo
- `examples/edconv-l3-v2.json` · sha256:ef2136819010 · sujo
- `examples/edconv-l3.json` · sha256:16a23fd86de5 · sujo
- `examples/empresa-chatgpt-v2.json` · sha256:a3f2a10c35f2 · sujo
- `examples/empresa-chatgpt.json` · sha256:feb75593f9c1 · sujo
- `examples/empresas-2027-en-v2.json` · sha256:324c3a9d1ce0 · sujo
- `examples/empresas-2027-en.json` · sha256:908f12e38fb4 · sujo
- `examples/empresas-2027-es-v2.json` · sha256:7b221127a6b4 · sujo
- `examples/empresas-2027-es.json` · sha256:9ae4854d5505 · sujo
- `examples/empresas-2027-v2.json` · sha256:1a682c49638b · sujo
- `examples/empresas-2027.json` · sha256:e4f1d8b77e9e · sujo
- `examples/emudhra-chave-4-v2.json` · sha256:4c0ff49dc558 · sujo
- `examples/emudhra-chave-4.json` · sha256:9d74ea643f0d · sujo
- `examples/escada-ia-carro-voador-v2.json` · sha256:75c18018f32f · sujo
- `examples/escada-ia-carro-voador.json` · sha256:6641990d7a5d · sujo
- `examples/esforco-fable-testes-v2-916.json` · sha256:80169187d862 · sujo
- `examples/esforco-fable-testes-v2.json` · sha256:0141f3d16666 · sujo
- `examples/esforco-fable-testes.json` · sha256:1e52d324e40f · sujo
<!-- handoff-estado:fim -->
