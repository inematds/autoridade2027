# autoridade2027 — el profesional en 2027: autoridad en YouTube, en las redes y en tu sitio

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![autoridade2027](guia/assets/banner-es.jpg)](https://inematds.github.io/autoridade2027/guia/es/)

🎬 Videos del proyecto (en portugués)

- Más allá de YouTube · [YouTube](https://www.youtube.com/watch?v=AvI653ovc2Q) · [Short](https://www.youtube.com/shorts/wpBmyAoGgJg)
- El paso a paso de los ocho videos · [YouTube](https://www.youtube.com/watch?v=CSgD9qfQgAM) · [Short](https://www.youtube.com/shorts/8CyzIzVOe8w)
- Qué cambia en YouTube en 2027 · [Ver el video](https://www.youtube.com/watch?v=zoF4YJ2p7CI) · [Ver el Short](https://www.youtube.com/shorts/QEVmXHGKsvk)
- Del video al carrusel de consejos · [Ver el video](https://www.youtube.com/watch?v=g9gq3cb6fSw) · [Ver el Short](https://www.youtube.com/shorts/GoZivMJYoCI)

## Qué es

**Tienes una profesión y quieres que te busquen por lo que sabes hacer, aunque la IA responda todo.**
Autoridad 2027 es un kit gratuito para convertir tu experiencia en ocho videos de YouTube dirigidos a una persona concreta: 3 sobre el problema de ella, 3 sobre tu manera de resolverlo y 2 de prueba. Sirve para profesionales liberales, para quienes trabajan en un oficio y para quienes están cambiando de carrera. Incluye los pedidos listos para tu IA, una ficha y un programa pequeño que revisa la ficha, hace la cuenta anuncio × cliente y arma el marcador por tema. Solo necesitas un celular y ganas de contar lo que has vivido.

Y no se queda solo en YouTube. Después de los ocho videos, las redes llevan a ellos: cada publicación lleva a tu canal y a tu sitio, y cada video se convierte en un carrusel de consejos con una imagen final de tus canales. El sitio es tu casa, lejos de las reglas de una sola plataforma. El siguiente escalón es un avatar tuyo explicando, con los kits de automatización de INEMA. Empieza simple, pero empieza.

El kit no promete clientes ni ingresos. Guía completa: https://inematds.github.io/autoridade2027/guia/es/

 · Short: https://youtube.com/shorts/wpBmyAoGgJg

 · Short: https://youtube.com/shorts/8CyzIzVOe8w

## Para empezar: pega este pedido en Claude Code (o en Codex)

```text
Lee el repositorio https://github.com/inematds/autoridade2027 (README, PROMPTS.es.md y exemplos/ficha.json). Descarga el kit, ejecuta las pruebas (python3 -m unittest discover -s testes) y dime el resultado. Después hazme una entrevista con el pedido 1 de PROMPTS.es.md, una pregunta a la vez, y sigue conmigo los pedidos 2, 3 y 4. Guarda mi ficha en meus-dados/ficha.json, ejecuta el confere y explícame en lenguaje sencillo qué falta. No inventes ningún caso, cliente ni número: si no te lo conté, pregúntame. No publiques nada y no envíes mis datos a ningún lugar. Responde en español.
```

Sin Claude Code ni Codex: abre el [PROMPTS.es.md](PROMPTS.es.md) y pega los pedidos en cualquier chat de IA.

## El proceso, de principio a fin

| # | paso | comando | quién lo hace |
|---|---|---|---|
| 1 | encontrar lo que solo tú viviste | pedido 1 del `PROMPTS.es.md` | 🧠 tú, con la IA haciendo preguntas |
| 2 | elegir a una persona | pedido 2 | 🧠 tú |
| 3 | encontrar la pregunta que ella escribe en el buscador de YouTube | pedido 3 + el buscador de YouTube | 🧠 tú |
| 4 | armar la ficha de los 8 videos | pedido 4 → `meus-dados/ficha.json` | 🤖 tu IA + 🧠 tú |
| 5 | revisar la ficha | `python3 ferramentas/autoridade.py confere meus-dados/ficha.json` | ⚙️ script |
| 6 | grabar y publicar, uno por vez | pedido 5 | 🧠 tú |
| 7 | anotar contactos y clientes de cada video | `meus-dados/videos.csv` (modelo en `modelos/videos-vazio.csv`) | 🧠 tú |
| 8 | leer el marcador y planificar el próximo ciclo | `python3 ferramentas/autoridade.py placar meus-dados/videos.csv` + pedido 6 | ⚙️ script + 🧠 tú |
| 9 | tener tu casa: un sitio tuyo con los videos y el siguiente paso | una página simple | 🧠 tú |
| 10 | poner la misma llamada en cada publicación, bio y descripción | pedido 7 | 🤖 tu IA + 🧠 tú |
| 11 | un carrusel de consejos de cada video, con imagen final de tus canales | pedido 8 (o el [carrossel-inema](https://github.com/inematds/carrossel-inema)) | 🤖 tu IA + 🧠 tú |
| 12 | después: avatar tuyo y publicación automática, con tu visto bueno antes de publicar | [promoavatar3](https://github.com/inematds/promoavatar3), [yt-pubx](https://github.com/inematds/yt-pubx), [yt-pub-x3](https://github.com/inematds/yt-pub-x3), [inemaccbot](https://github.com/inematds/inemaccbot) | 🤖 robots + 🧠 tú apruebas |

La cuenta anuncio × cliente, con tus números:
`python3 ferramentas/autoridade.py conta --views 2000 --receita-mil 5 --contatos 10 --fechados 2 --valor 800`

## Las fuentes (páginas leídas el 03/12/2026)

| hecho | fuente |
|---|---|
| A partir del 1/02/2027, un canal nuevo necesita 8.000 horas en 12 meses o 20 millones de visualizaciones de Shorts en 90 días para ganar con anuncios; los 1.000 suscriptores se mantienen; quienes ya están en el programa no se ven afectados por la nueva entrada | [Blog de YouTube, 10/08/2026](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/) |
| Hoy: 1.000 suscriptores + 4.000 horas en 12 meses o 10 millones de visualizaciones de Shorts en 90 días | [Ayuda de YouTube](https://support.google.com/youtube/answer/72851?hl=en) |
| El 48 % señala a los influencers especialistas y de nicho como los que más influyen en la compra; el 6 % elige por el número de seguidores; el 81 % ya compró por recomendación de un influencer | [YouPix y Nielsen, mil personas, mayo de 2026 (Meio & Mensagem)](https://www.meioemensagem.com.br/midia/instagram-lidera-a-influencia-na-decisao-de-compra) |
| YouTube es el sitio más citado en AI Overviews (37 % de las respuestas con fuente) y en el Modo IA (27 %) de Google; el 69,3 % de los videos largos citados por esas dos y por Gemini tienen menos de 10 mil visualizaciones. EE. UU., en inglés. En ChatGPT aparece en el 0,13 % | [Profound, agosto a noviembre de 2026](https://www.tryprofound.com/blog/youtube-is-the-most-cited-domain-in-google-ai-overviews-and-ai-mode) |

## Instalación técnica

- **Requisito previo:** Python 3. Nada que instalar, nada va a internet.
- `ferramentas/autoridade.py`: `confere` (ficha), `conta` (anuncio × cliente), `placar` (resultado por tema). Sale con 0 si está correcto, 1 si la ficha tiene fallas, 2 si el archivo o los números no sirven.
- `PROMPTS.es.md` (y `PROMPTS.md` en portugués): los 8 pedidos (6 del canal, 2 de las redes). `modelos/`: ficha y hoja de cálculo vacías. `exemplos/`: ficha y hoja de cálculo **inventadas**, solo para mostrar el formato.
- `meus-dados/` queda fuera del git a propósito.
- Pruebas: `python3 -m unittest discover -s testes` (15).

Licencia MIT. Kit de [INEMA.CLUB](https://inema.club).
