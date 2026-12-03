# autoridade2027 — o profissional em 2027: autoridade e YouTube

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![autoridade2027](guia/assets/banner.jpg)](https://inematds.github.io/autoridade2027/guia/)

## O que é

**Você tem uma profissão e quer ser procurado pelo que sabe fazer, mesmo com a IA respondendo tudo.**
O Autoridade 2027 é um kit gratuito para transformar a sua experiência em oito vídeos no YouTube para uma pessoa certa: 3 sobre o problema dela, 3 sobre o seu jeito de resolver e 2 de prova. Serve para profissional liberal, quem trabalha com ofício e quem está mudando de carreira. Traz os pedidos prontos para a sua IA, uma ficha e um programa pequeno que confere a ficha, faz a conta anúncio × cliente e monta o placar por assunto. Precisa de um celular e de vontade de contar o que viveu.

O kit não promete cliente nem renda. Guia completo: https://inematds.github.io/autoridade2027/guia/

## Para começar: cole este pedido no Claude Code (ou no Codex)

```text
Leia o repositório https://github.com/inematds/autoridade2027 (README, PROMPTS.md e exemplos/ficha.json). Baixe o kit, rode os testes (python3 -m unittest discover -s testes) e me diga o resultado. Depois me entreviste com o pedido 1 do PROMPTS.md, uma pergunta por vez, e siga os pedidos 2, 3 e 4 comigo. Grave a minha ficha em meus-dados/ficha.json, rode o confere e me explique em linguagem simples o que falta. Não invente nenhum caso, cliente ou número: se eu não contei, pergunte. Não publique nada e não mande meus dados para lugar nenhum.
```

Sem Claude Code nem Codex: abra o [PROMPTS.md](PROMPTS.md) e cole os pedidos em qualquer chat de IA.

## O processo, do início ao fim

| # | passo | comando | quem faz |
|---|---|---|---|
| 1 | achar o que só você viveu | pedido 1 do `PROMPTS.md` | 🧠 você, com a IA perguntando |
| 2 | escolher uma pessoa | pedido 2 | 🧠 você |
| 3 | achar a pergunta que ela digita na busca do YouTube | pedido 3 + a busca do YouTube | 🧠 você |
| 4 | montar a ficha dos 8 vídeos | pedido 4 → `meus-dados/ficha.json` | 🤖 sua IA + 🧠 você |
| 5 | conferir a ficha | `python3 ferramentas/autoridade.py confere meus-dados/ficha.json` | ⚙️ script |
| 6 | gravar e publicar, um por vez | pedido 5 | 🧠 você |
| 7 | anotar contatos e clientes de cada vídeo | `meus-dados/videos.csv` (modelo em `modelos/videos-vazio.csv`) | 🧠 você |
| 8 | ler o placar e planejar o próximo ciclo | `python3 ferramentas/autoridade.py placar meus-dados/videos.csv` + pedido 6 | ⚙️ script + 🧠 você |

A conta anúncio × cliente, com os seus números:
`python3 ferramentas/autoridade.py conta --views 2000 --receita-mil 5 --contatos 10 --fechados 2 --valor 800`

## As fontes (páginas lidas em 03/12/2026)

| fato | fonte |
|---|---|
| A partir de 1º/02/2027, canal novo precisa de 8.000 horas em 12 meses ou 20 milhões de visualizações de Shorts em 90 dias para ganhar com anúncio; os 1.000 inscritos continuam; quem já está no programa não é afetado pela nova entrada | [Blog do YouTube, 10/08/2026](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/) |
| Hoje: 1.000 inscritos + 4.000 horas em 12 meses ou 10 milhões de visualizações de Shorts em 90 dias | [Ajuda do YouTube](https://support.google.com/youtube/answer/72851?hl=en) |
| 48% apontam influenciadores especialistas e de nicho como os que mais influenciam a compra; 6% escolhem pelo número de seguidores; 81% já compraram por indicação de influenciador | [YouPix e Nielsen, mil pessoas, maio de 2026 (Meio & Mensagem)](https://www.meioemensagem.com.br/midia/instagram-lidera-a-influencia-na-decisao-de-compra) |
| YouTube é o site mais citado no AI Overviews (37% das respostas com fonte) e no Modo IA (27%) do Google; 69,3% dos vídeos longos citados por essas duas e pelo Gemini têm menos de 10 mil visualizações. EUA, em inglês. No ChatGPT aparece em 0,13% | [Profound, agosto a novembro de 2026](https://www.tryprofound.com/blog/youtube-is-the-most-cited-domain-in-google-ai-overviews-and-ai-mode) |

## Instalação técnica

- **Pré-requisito:** Python 3. Nada para instalar, nada vai para a internet.
- `ferramentas/autoridade.py`: `confere` (ficha), `conta` (anúncio × cliente), `placar` (resultado por assunto). Sai 0 se está certo, 1 se a ficha tem falha, 2 se o arquivo ou os números não servem.
- `PROMPTS.md`: os 6 pedidos. `modelos/`: ficha e planilha vazias. `exemplos/`: ficha e planilha **inventadas**, só para mostrar o formato.
- `meus-dados/` fica fora do git de propósito.
- Testes: `python3 -m unittest discover -s testes` (15).

Licença MIT. Kit do [INEMA.CLUB](https://inema.club).
