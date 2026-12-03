import copy, json, subprocess, sys, unittest
from pathlib import Path
R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / "ferramentas"))
import autoridade as a
FICHA = json.loads((R / "exemplos/ficha.json").read_text(encoding="utf-8"))


def roda(*args):
    return subprocess.run([sys.executable, str(R / "ferramentas/autoridade.py"), *args], capture_output=True, text=True, cwd=R)


class Ficha(unittest.TestCase):
    def com(self, **k):
        f = copy.deepcopy(FICHA); f.update(k); return a.confere(f)

    def test_exemplo_pronto(self): self.assertEqual(a.confere(FICHA), [])
    def test_publico_vago(self): self.assertTrue(any("vago" in x for x in self.com(quem="todo mundo que quer vender mais hoje")))
    def test_publico_curto(self): self.assertTrue(any("curto" in x for x in self.com(quem="pequenas empresas")))
    def test_sem_proximo_passo(self): self.assertIn("falta 'proximo_passo'", self.com(proximo_passo=""))
    def test_falta_video(self): self.assertTrue(any("'prova': 1" in x for x in self.com(videos=FICHA["videos"][:-1])))
    def test_ficha_vazia(self): self.assertGreaterEqual(len(a.confere({})), 8)

    def test_video(self):
        for campo, valor, espera in (("vivido", "", "vivido"), ("autorizado", False, "autorizado"),
                                     ("titulo", "Renda passiva em 7 dias", "promessa"), ("etapa", "topo", "não existe")):
            f = copy.deepcopy(FICHA); f["videos"][-1][campo] = valor
            self.assertTrue(any(espera in x for x in a.confere(f)), campo)

    def test_titulo_repetido(self):
        f = copy.deepcopy(FICHA); f["videos"][1]["titulo"] = f["videos"][0]["titulo"]
        self.assertIn("há título repetido", a.confere(f))


class Conta(unittest.TestCase):
    def test_conta(self):
        r = a.conta(2000, 5, 10, 2, 800)
        self.assertEqual((r["anuncio"], r["cliente"], r["views_para_empatar"]), (10, 1600, 320000))

    def test_sem_cliente_nao_ganha(self): self.assertEqual(a.conta(2000, 5, 10, 0, 800)["cliente"], 0)
    def test_anuncio_zero(self): self.assertIsNone(a.conta(100, 0, 1, 1, 10)["views_para_empatar"])

    def test_recusa(self):
        for n in ((0, 5, 1, 1, 1), (10, 5, 1, 2, 1), (10, -5, 1, 1, 1)):
            with self.assertRaises(ValueError): a.conta(*n)


class Placar(unittest.TestCase):
    def test_ordem_por_receita_e_nao_por_views(self):
        r = a.placar([dict(assunto="A", views="100", contatos="2", clientes="1", receita="500"),
                      dict(assunto="B", views="9000", contatos="1", clientes="0", receita="0")])
        self.assertEqual([x["assunto"] for x in r], ["A", "B"]); self.assertEqual(r[0]["receita_por_mil"], 5000)

    def test_linha_ruim(self):
        with self.assertRaises(ValueError): a.placar([dict(assunto="A", views="muitas", contatos="", clientes="", receita="")])


class Linha(unittest.TestCase):
    def test_saidas(self):
        self.assertEqual(roda("confere", "exemplos/ficha.json").returncode, 0)
        self.assertEqual(roda("placar", "exemplos/videos.csv").returncode, 0)
        self.assertEqual(roda("confere", "nao-existe.json").returncode, 2)
        self.assertEqual(roda("conta", "--views", "0", "--receita-mil", "5", "--contatos", "1", "--fechados", "1", "--valor", "1").returncode, 2)


if __name__ == "__main__":
    unittest.main()
