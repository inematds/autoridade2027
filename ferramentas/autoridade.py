#!/usr/bin/env python3
"""autoridade.py — três contas do kit Autoridade 2027. Só Python 3, sem instalar nada, sem internet.

  python3 ferramentas/autoridade.py confere exemplos/ficha.json
      confere a ficha (uma pessoa, um problema, 3+3+2 vídeos, prova real) e diz o que está vago
  python3 ferramentas/autoridade.py conta --views 2000 --receita-mil 5 --contatos 10 --fechados 2 --valor 800
      compara o mesmo vídeo pago por anúncio e pago por cliente, com os SEUS números
  python3 ferramentas/autoridade.py placar exemplos/videos.csv
      lê a planilha dos vídeos e mostra qual assunto traz conversa e cliente

Sai 0 se está tudo certo, 1 se a ficha tem falha, 2 se o arquivo ou os números não servem.
"""
import argparse, csv, json, sys
from pathlib import Path

ETAPAS = {"problema": 3, "jeito": 3, "prova": 2}
VAGO = ("todo mundo", "todos", "qualquer pessoa", "pessoas em geral", "empreendedores em geral", "público geral")
PROMESSA = ("garantido", "garantia de renda", "fique rico", "dinheiro fácil", "sem esforço", "renda passiva")


def confere(f):
    """Devolve a lista de falhas da ficha (vazia = pronta para gravar)."""
    falhas = []
    for campo in ("quem", "problema", "resultado", "busca", "proximo_passo"):
        v = str(f.get(campo, "")).strip()
        if not v:
            falhas.append(f"falta '{campo}'")
    quem = str(f.get("quem", "")).lower()
    if any(v in quem for v in VAGO):
        falhas.append("'quem' está vago: descreva UMA pessoa, com a profissão e o momento dela")
    elif quem and len(quem.split()) < 6:
        falhas.append("'quem' está curto: diga quem é e o que está acontecendo com ela agora")
    videos = f.get("videos") or []
    if not isinstance(videos, list) or not all(isinstance(v, dict) for v in videos):
        return falhas + ["'videos' precisa ser uma lista de vídeos"]
    for etapa, n in ETAPAS.items():
        tem = sum(v.get("etapa") == etapa for v in videos)
        if tem != n:
            falhas.append(f"etapa '{etapa}': {tem} vídeo(s), precisa de {n}")
    titulos = [str(v.get("titulo", "")).strip().lower() for v in videos]
    if len(set(titulos)) < len(titulos):
        falhas.append("há título repetido")
    for i, v in enumerate(videos, 1):
        t = str(v.get("titulo", "")).strip()
        if not t:
            falhas.append(f"vídeo {i}: sem título")
        if v.get("etapa") not in ETAPAS:
            falhas.append(f"vídeo {i}: etapa '{v.get('etapa')}' não existe (use problema, jeito ou prova)")
        if not str(v.get("vivido", "")).strip():
            falhas.append(f"vídeo {i}: falta 'vivido' (o que VOCÊ fez, viu ou errou; a IA não tem isso)")
        if v.get("etapa") == "prova" and v.get("autorizado") is not True:
            falhas.append(f"vídeo {i}: prova sem 'autorizado': true (o caso é seu ou a pessoa deixou mostrar?)")
        if any(p in t.lower() for p in PROMESSA):
            falhas.append(f"vídeo {i}: promessa que você não pode garantir no título")
    return falhas


def conta(views, receita_mil, contatos, fechados, valor):
    """Receita do mesmo vídeo por anúncio e por cliente. Tudo é número de quem usa."""
    if min(views, receita_mil, contatos, fechados, valor) < 0:
        raise ValueError("número negativo")
    if views == 0:
        raise ValueError("views precisa ser maior que zero")
    if fechados > contatos:
        raise ValueError("mais clientes fechados do que contatos")
    anuncio, cliente = views / 1000 * receita_mil, fechados * valor
    return {"anuncio": anuncio, "cliente": cliente, "cliente_por_mil": cliente / views * 1000,
            "views_para_empatar": cliente / receita_mil * 1000 if receita_mil else None}


def placar(linhas):
    """Soma por assunto: views, contatos, clientes, receita. Ordena por receita por mil views."""
    soma = {}
    for n, l in enumerate(linhas, 2):
        try:
            v = [float(l[c] or 0) for c in ("views", "contatos", "clientes", "receita")]
        except (KeyError, ValueError, TypeError):
            raise ValueError(f"linha {n}: precisa de views, contatos, clientes e receita em número")
        if min(v) < 0:
            raise ValueError(f"linha {n}: número negativo")
        s = soma.setdefault((l.get("assunto") or "sem assunto").strip(), [0, 0, 0, 0, 0])
        s[0] += 1
        for i, x in enumerate(v, 1):
            s[i] += x
    saida = [{"assunto": a, "videos": q, "views": vi, "contatos": co, "clientes": cl, "receita": re,
              "contatos_por_video": co / q, "receita_por_mil": re / vi * 1000 if vi else 0}
             for a, (q, vi, co, cl, re) in soma.items()]
    return sorted(saida, key=lambda x: (-x["receita_por_mil"], -x["contatos_por_video"]))


def reais(v):
    return "R$ " + f"{v:,.2f}".replace(",", "#").replace(".", ",").replace("#", ".")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    s.add_parser("confere").add_argument("ficha")
    c = s.add_parser("conta")
    for a in ("views", "receita-mil", "contatos", "fechados", "valor"):
        c.add_argument("--" + a, type=float, required=True)
    s.add_parser("placar").add_argument("csv")
    a = p.parse_args(argv)
    try:
        if a.cmd == "confere":
            ficha = json.loads(Path(a.ficha).read_text(encoding="utf-8"))
            if not isinstance(ficha, dict):
                raise ValueError("a ficha precisa ser um objeto JSON")
            falhas = confere(ficha)
            print("\n".join("falta acertar: " + f for f in falhas) or "ficha pronta: 8 vídeos, 3 do problema, 3 do jeito, 2 da prova")
            return 1 if falhas else 0
        if a.cmd == "conta":
            r = conta(a.views, a.receita_mil, a.contatos, a.fechados, a.valor)
            print(f"{a.views:.0f} views pagas por anúncio: {reais(r['anuncio'])}")
            print(f"o mesmo vídeo, com {a.fechados:.0f} cliente(s): {reais(r['cliente'])}")
            if r["views_para_empatar"] is not None:
                print(f"para o anúncio empatar: {r['views_para_empatar']:.0f} views")
            return 0
        with open(a.csv, encoding="utf-8-sig", newline="") as f:
            r = placar(list(csv.DictReader(f)))
        if not r:
            raise ValueError("planilha vazia")
        print(f"{'assunto':<28}{'vídeos':>7}{'views':>8}{'contatos/vídeo':>16}{'clientes':>10}{'receita/mil views':>20}")
        for x in r:
            print(f"{x['assunto'][:27]:<28}{x['videos']:>7}{x['views']:>8.0f}{x['contatos_por_video']:>16.1f}{x['clientes']:>10.0f}{reais(x['receita_por_mil']):>20}")
        return 0
    except (OSError, ValueError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
