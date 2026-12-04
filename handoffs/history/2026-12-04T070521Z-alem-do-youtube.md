# Handoff — 2026-12-04 — Autoridade 2027: vídeos relançados, PROMPTS EN/ES, portal, Telegram, fila furada e 3ª leva de shorts

## Projeto e escopo
Kit autoridade2027, raiz `~/projetos/autoridade2027` (público inematds/autoridade2027, guia https://inematds.github.io/autoridade2027/guia/). Vídeos em `~/projetos/explicavideos/textos/autoridade2027*`. Pedidos do Nei nesta sessão (citados): "manda os videos continuarem"; "vc pode fazer agor pq troquei a provedor termine tudo q tenha q fazer neste projeto"; "coloque a guia no portal no inema.tds e inema.ncia aborda confome o grupo fura a fila"; "quero video 9x16 lives1,3,4,8,11 crie novos virais sobre esta oportundiade e cta oferecendo o kit no inema.club colque a criar usando o claude inematds apos as 6 da manha (ok)".

## Objetivo atual
(1) 2ª leva autoridade2027b (lives1, lives3; 16:9 + 9:16) chegar à fila do x3 com PUBLICADO.md — vigias fazem. (2) 3ª leva autoridade2027c: 5 shorts 9:16 (lives1/3/4/8/11) agendados a partir das 06:00 de 04/12 pela conta inematds — vigias fazem. Pronto = MP4 conferido, item no x3, PUBLICADO.md, CONTINUAR.resultado FEITO.

## Estado aceito
- [confirmed] PROMPTS.en.md e PROMPTS.es.md criados; guia EN/ES e README EN/ES apontam para eles (âncoras dos pedidos 7 e 8); VERSION 0.2.1; CLAUDE.md com regra e Lesson atualizadas — evidência: commit 6535b23 (push feito)
- [confirmed] Portal: descrição do autoridade2027 em communityProjects atualizada + entrada "atualizado" 2026-12-04 no topo de projectUpdatesData + enrichment "saida" — evidência: portal 20f0e17, inemabuscas 4bd32a4, inemapro af5aaf7 (publica.sh)
- [confirmed] Telegram: INEMA.TDS https://t.me/c/2174331656/5748 e INEMA.NCIA https://t.me/c/2414677686/1206, cada um com ângulo do grupo, capa, link do guia e do vídeo; MENU e VIP 306 atualizados — evidência: arquivo: ~/projetos/telegramtopicosindex/logs/postagens.jsonl
- [confirmed] Fila furada no lives1 da 1ª leva: item 4265 `quando` → 2026-12-04 03:09 (backup data/x3.db.bak-20261204-antes-4265-furar-fila); publicado https://www.youtube.com/watch?v=zoF4YJ2p7CI; o Short 4266 já tinha saído (https://www.youtube.com/watch?v=QEVmXHGKsvk) — evidência: arquivo: ~/projetos/output/autoridade2027-lives1-20261203/PUBLICADO.md
- [confirmed] 2ª leva relançada às 02:41 (provedor trocado), vigias autoridade2027b-lives1#t2 (msg 2215) e -lives3#t2 (msg 2216); às 02:44 na fase avatar — evidência: arquivo: ~/projetos/explicavideos/textos/autoridade2027b-lives1/cadeia.log
- [confirmed] 3ª leva montada: `~/projetos/explicavideos/textos/autoridade2027c/` (roda.sh com CLAUDE_CONFIG_DIR=~/.claude-inematds, MAXCH 1500, MAXDUR 105; avatar-fila.sh; regras-comuns.md) e autoridade2027c-livesN/ (pedido.txt, regras.md, CONTINUAR.md); timers ev-autoridade2027c-lN 06:00/06:15/06:30/06:45/07:00 e vigias 5 min antes — evidência: arquivo: ~/projetos/explicavideos/textos/autoridade2027c/roda.sh

## Proposto / tentado, não confirmado
- [?] Vigia autoridade2027-l1-link pôr o vídeo zoF4YJ2p7CI no #video do guia (às 03:13 ainda "esperando")
- [?] Conta inematds com cota às 06:00 (reset 05:40) e se o claude -p dela roda o Opus 5.5 — não testado
- [?] Resultado das 2 cadeias da 2ª leva e das 5 da 3ª leva

## Decisões
- Furar a fila do x3 = `update itens set quando='<agora>' where id=<item> and quando='fila'` com backup antes; o hub publica como item vencido (o x3 não tem comando para isso; regra antiga "nada fura a fila" vencida pela ordem do Nei para o lives1). Aplicado também nos bilhetes do lives1 da 2ª e da 3ª leva; os lives3/4/8/11 da 3ª leva ficam na fila normal.
- Tradução feita com inema-traduz pela conta padrão (a inematds estava no limite), só desta vez; config não mudou.
- Capa do NCIA trocada de "SUA VIVÊNCIA VENDE" para "VIVÊNCIA GERA CONFIANÇA" (kit não promete venda).

## Não fazer (restrições e travas)
- Não inventar caso, cliente, número; sem promessa de renda; sem youtuber/curso de terceiros — fonte: `CLAUDE.md`
- Não rodar o tradutor direto em `guia/` — fonte: `CLAUDE.md` (Lessons)
- Não reenviar avatar ao HeyGen; API HeyGen só leitura; nunca trocar de plano — fonte: CONTINUAR.md de cada pasta
- Nunca `yt-pubx publicar` direto; publicação pela fila do x3 — fonte: CONTINUAR.md
- Não mexer nos vigias das outras levas — fonte: CONTINUAR.md
- Excluir algo no Telegram só com aprovação individual do Nei — fonte: CLAUDE.md global
- Short da 3ª leva não vai para guia, portal nem Telegram — fonte: autoridade2027c/regras-comuns.md

## Arquivos alterados
- `PROMPTS.en.md`, `PROMPTS.es.md` (novos), `guia/en/index.html`, `guia/es/index.html`, `README.en.md`, `README.es.md`, `VERSION`, `CLAUDE.md` — commit 6535b23
- Fora: portal (courses.ts, Portal.tsx), inemapro-mono enrichment.json; ~/projetos/output/posts-telegram/2026-12-04-autoridade2027-{tds,ncia}.md + capas; explicavideos/textos/autoridade2027c* (não commitado); autoridade2027b-lives1/CONTINUAR.md (passo de furar a fila); x3.db item 4265; PUBLICADO.md do lives1 1ª leva

## Verificação
- Rodado: `python3 -m unittest discover -s testes` → OK (15)
- Rodado: `traduz-pagina-codex.py check --base guia` → en OK, es OK; contagem de tags igual nas 3 línguas (92/35/39)
- Rodado: publica.sh do portal → testes OK, 3 pushes
- Rodado: `yt-pub-x3 esperar 4265` → Publicado
- Não rodado: Pages/Vercel no ar (regra de não cutucar deploy)

## Estado em execução
- systemd --user: ev-autoridade2027b-l1-2 e -l3-2 (rodando desde 02:41); timers ev-autoridade2027c-l{1,3,4,8,11} e -vigia (06:00–07:00). Parar: `systemctl --user stop <unidade>`
- Vigias continua: autoridade2027b-lives1/3 (#t2), autoridade2027-l1-link, autoridade2027-l3-link; os da 3ª leva entram às 05:55–06:55
- Servidores/portas: nenhum

## Perguntas abertas e adiados
- Aberta: furar a fila também nos lives3/4/8/11 da 3ª leva?
- Aberta: refazer a arte `guia/assets/banner-grade*.jpg` (sem os degraus novos)?

## Pela metade
- 2ª leva: avatar em andamento desde 02:44; falta visual, entrega, fila (lives1 fura), PUBLICADO.md e embed no guia (vigias)
- 3ª leva: tudo agendado; nada rodou ainda

## Próxima ação exata
Depois das 07:00, `python3 ~/projetos/wifi/continua/continua.py --status | grep autoridade2027` e a última linha de cada `cadeia.log` em `~/projetos/explicavideos/textos/autoridade2027{b,c}-lives*/`; se alguma ficha falhar por cota, reagendar como o CONTINUAR.md manda. Furar fila em outros canais precisa do OK do Nei.

## Mapa de retomada
- `~/projetos/explicavideos/textos/autoridade2027c/regras-comuns.md` e `autoridade2027c-lives*/CONTINUAR.md`
- `~/projetos/explicavideos/textos/autoridade2027b-lives1/CONTINUAR.md`
- `PROMPTS.en.md`, `PROMPTS.es.md`

## Perguntas-teste
1. Qual é a tarefa atual e o critério de pronto? → 2ª leva (lives1, lives3) e 3ª leva (5 shorts 9:16 lives1/3/4/8/11) na fila do x3 com PUBLICADO.md, feitas pelos vigias — fonte: ~/projetos/explicavideos/textos/autoridade2027c/regras-comuns.md — chave: `9x16`
2. Qual foi a última decisão e por quê? → criar 5 shorts 9:16 da oportunidade com CTA do kit no inema.club, pela conta inematds a partir das 06:00, porque o Nei pediu — fonte: autoridade2027c/roda.sh — chave: `inematds`
3. O que não pode mudar? → não reenviar avatar ao HeyGen; publicação só pela fila do x3 (furar = mudar `quando` no x3.db com backup) — fonte: CONTINUAR.md — chave: `HeyGen` | `x3`
4. O que está pela metade? → 2ª leva no avatar e 3ª leva agendada (timers ev-autoridade2027c 06:00–07:00) — fonte: cadeia.log e systemctl — chave: `autoridade2027c`
5. Qual é a próxima ação e precisa de aprovação? → depois das 07:00 conferir continua --status e os cadeia.log; furar fila nos outros canais só com OK do Nei — fonte: só nesta conversa — chave: `cadeia.log`

## Checagem de compartilhamento
- Sem segredos, tokens, cookies, dados pessoais ou endpoints privados: sim


<!-- handoff-estado:inicio -->
## Estado gravado pelo script (não editar)

Gravado por handoff-grava.py no momento do handoff. `--conferir` compara com o projeto agora.

- commit: 82eb041883dfe0481baefc54f33350b617a34c06 · branch: main
- arquivos sujos fora de handoffs/: 0
- `CLAUDE.md` · sha256:3e838fdc2bc9 · citado
- `PROMPTS.en.md` · sha256:d3a2ae7be5f0 · citado
- `PROMPTS.es.md` · sha256:40401a071427 · citado
- `guia/en/index.html` · sha256:1fd48590ac48 · citado
- `guia/es/index.html` · sha256:9c5b0687b16a · citado
- `README.en.md` · sha256:869f8ef14a9e · citado
- `README.es.md` · sha256:32b2bef5c600 · citado
- `VERSION` · sha256:71015c979ccb · citado

### Repo do trabalho: /home/nmaldaner/projetos/explicavideos
- commit: c85112704101e2767310fdc93b77a0b10844e694 · branch: main
- arquivos sujos: 548 (lista cortada)
- impressão de todos os sujos: 2f542263a935e892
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
