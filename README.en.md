# autoridade2027 — the professional in 2027: authority on YouTube, on social media, and on your own site

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![autoridade2027](guia/assets/banner-en.jpg)](https://inematds.github.io/autoridade2027/guia/en/)

🎬 Project videos (in Portuguese)

- Beyond YouTube · [YouTube](https://www.youtube.com/watch?v=AvI653ovc2Q) · [Short](https://www.youtube.com/shorts/wpBmyAoGgJg)
- The eight-video walkthrough · [YouTube](https://www.youtube.com/watch?v=CSgD9qfQgAM) · [Short](https://www.youtube.com/shorts/8CyzIzVOe8w)
- What’s changing on YouTube in 2027 · [Watch the video](https://www.youtube.com/watch?v=zoF4YJ2p7CI) · [Watch the Short](https://www.youtube.com/shorts/QEVmXHGKsvk)
- From video to a carousel of tips · [Watch the video](https://www.youtube.com/watch?v=g9gq3cb6fSw) · [Watch the Short](https://www.youtube.com/shorts/GoZivMJYoCI)

## What it is

**You have a profession and you want to be sought out for what you know how to do, even with AI answering everything.**
Authority 2027 is a free kit that turns your experience into eight YouTube videos for one specific person: 3 about their problem, 3 about your way of solving it, and 2 as proof. It works for independent professionals, people who work in a trade, and people changing careers. It includes ready-made prompts for your AI, a sheet, and a small program that checks the sheet, runs the ad × customer math, and builds the scoreboard by topic. You need a phone and a willingness to tell what you've lived through.

And it doesn't stop at YouTube. After the eight videos, social media points to them: every post leads to your channel and your site, and each video becomes a carousel of tips with a closing image of your channels. The site is your home, away from the rules of any single platform. The next step up is an avatar of you explaining, using INEMA's automation kits. Start simple, but start.

The kit doesn't promise customers or income. Full guide: https://inematds.github.io/autoridade2027/guia/en/

 · Short: https://youtube.com/shorts/wpBmyAoGgJg

 · Short: https://youtube.com/shorts/8CyzIzVOe8w

## To get started: paste this request into Claude Code (or Codex)

```text
Read the repository https://github.com/inematds/autoridade2027 (README, PROMPTS.en.md and exemplos/ficha.json). Download the kit, run the tests (python3 -m unittest discover -s testes) and tell me the result. Then interview me with request 1 from PROMPTS.en.md, one question at a time, and follow requests 2, 3 and 4 with me. Save my sheet in meus-dados/ficha.json, run the confere command and explain to me in plain language what is missing. Don't invent any case, client or number: if I haven't told you, ask. Don't publish anything and don't send my data anywhere. Answer in English.
```

Without Claude Code or Codex: open [PROMPTS.en.md](PROMPTS.en.md) and paste the prompts into any AI chat.

## The process, from start to finish

| # | step | command | who does it |
|---|---|---|---|
| 1 | find what only you have lived through | prompt 1 of `PROMPTS.en.md` | 🧠 you, with the AI asking questions |
| 2 | choose one person | prompt 2 | 🧠 you |
| 3 | find the question they type into YouTube search | prompt 3 + the YouTube search | 🧠 you |
| 4 | build the sheet for the 8 videos | prompt 4 → `meus-dados/ficha.json` | 🤖 your AI + 🧠 you |
| 5 | check the sheet | `python3 ferramentas/autoridade.py confere meus-dados/ficha.json` | ⚙️ script |
| 6 | record and publish, one at a time | prompt 5 | 🧠 you |
| 7 | note the contacts and customers from each video | `meus-dados/videos.csv` (template in `modelos/videos-vazio.csv`) | 🧠 you |
| 8 | read the scoreboard and plan the next cycle | `python3 ferramentas/autoridade.py placar meus-dados/videos.csv` + prompt 6 | ⚙️ script + 🧠 you |
| 9 | have your own home: a site of your own with the videos and the next step | a simple page | 🧠 you |
| 10 | put the same call to action in every post, bio, and description | prompt 7 | 🤖 your AI + 🧠 you |
| 11 | a carousel of tips from each video, with a closing image of your channels | prompt 8 (or [carrossel-inema](https://github.com/inematds/carrossel-inema)) | 🤖 your AI + 🧠 you |
| 12 | later: an avatar of you and automatic publishing, with your OK before anything goes live | [promoavatar3](https://github.com/inematds/promoavatar3), [yt-pubx](https://github.com/inematds/yt-pubx), [yt-pub-x3](https://github.com/inematds/yt-pub-x3), [inemaccbot](https://github.com/inematds/inemaccbot) | 🤖 robots + 🧠 you approve |

The ad × customer math, with your numbers:
`python3 ferramentas/autoridade.py conta --views 2000 --receita-mil 5 --contatos 10 --fechados 2 --valor 800`

## Sources (pages read on December 3, 2026)

| fact | source |
|---|---|
| Starting February 1, 2027, a new channel needs 8,000 hours in 12 months or 20 million Shorts views in 90 days to earn from ads; the 1,000 subscribers still apply; those already in the program are not affected by the new entry requirement | [YouTube blog, August 10, 2026](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/) |
| Today: 1,000 subscribers + 4,000 hours in 12 months or 10 million Shorts views in 90 days | [YouTube Help](https://support.google.com/youtube/answer/72851?hl=en) |
| 48% point to specialist and niche influencers as the ones who most influence their purchases; 6% choose based on follower count; 81% have already bought on an influencer's recommendation | [YouPix and Nielsen, one thousand people, May 2026 (Meio & Mensagem)](https://www.meioemensagem.com.br/midia/instagram-lidera-a-influencia-na-decisao-de-compra) |
| YouTube is the most cited site in Google's AI Overviews (37% of answers with a source) and AI Mode (27%); 69.3% of the long videos cited by those two and by Gemini have fewer than 10 thousand views. US, in English. In ChatGPT it appears in 0.13% | [Profound, August to November 2026](https://www.tryprofound.com/blog/youtube-is-the-most-cited-domain-in-google-ai-overviews-and-ai-mode) |

## Technical installation

- **Prerequisite:** Python 3. Nothing to install, nothing goes to the internet.
- `ferramentas/autoridade.py`: `confere` (sheet), `conta` (ad × customer), `placar` (result by topic). Exits 0 if correct, 1 if the sheet has a flaw, 2 if the file or the numbers are unusable.
- `PROMPTS.en.md` (and `PROMPTS.md` in Portuguese): the 8 prompts (6 for the channel, 2 for social media). `modelos/`: blank profile sheet and spreadsheet. `exemplos/`: **made-up** profile sheet and spreadsheet, just to show the format.
- `meus-dados/` is kept out of git on purpose.
- Tests: `python3 -m unittest discover -s testes` (15).

MIT License. Kit from [INEMA.CLUB](https://inema.club).
