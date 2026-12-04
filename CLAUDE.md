# CLAUDE.md — autoridade2027

Kit "Autoridade 2027": uma pessoa, oito vídeos (3 do problema, 3 do seu jeito, 2 de prova), um próximo passo e um placar por assunto. Desde a 0.2.0 vai além do YouTube: site próprio como casa, a mesma chamada em todas as redes, carrossel de dicas por vídeo e, depois, avatar e automação com os kits do INEMA. Autor dos commits: `inematds <inematds@gmail.com>`.

- A história é de quem usa: nunca inventar caso, cliente, número ou depoimento. Sem promessa de renda.
- Dados pessoais de quem usa ficam em `meus-dados/` (fora do git).
- Fatos externos só com fonte e data (tabela no README). As regras do YouTube mudam: conferir na página oficial antes de atualizar.
- Sem youtuber, curso ou mentoria de terceiros em nada do repo.
- Testes: `python3 -m unittest discover -s testes` (15). Guia em `guia/` (PT/EN/ES); mudou o PT, retraduza. `PROMPTS.md` tem `PROMPTS.en.md` e `PROMPTS.es.md` (desde a 0.2.1): mudou um pedido, retraduza os dois e confira as âncoras dos pedidos 7 e 8 no guia EN/ES.

## Self-learning

When I correct you, or you catch yourself making a mistake: before continuing, add the lesson as a one-line rule under ## Lessons, so it never happens again.

## Lessons
- Retraduzir o guia: rodar o `traduz-pagina-codex.py` numa cópia (scratch) e enxertar só as seções mudadas em `guia/en|es`; rodar direto desfaz os ajustes manuais (banner-en/es, texto dos `<pre>`, links para `PROMPTS.en.md`/`PROMPTS.es.md` com âncoras, números 1,000/R$) e a frase do "Você"/"A IA" sai no imperativo errado.
