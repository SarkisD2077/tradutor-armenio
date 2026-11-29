import json, pathlib, tempfile, unittest
from validar_dados import validar_arquivo, validar_pasta

def frase(**kw):
    base = {"id": "oc-0001", "pt": "Bom dia.", "hy": "Բարի լոյս։", "transliteracao": "Pari luys.",
            "guia_pronuncia_br": "Pa-RI luis.", "registro": "informal", "status": "pendente",
            "revisado_por": None, "notas": []}
    base.update(kw)
    return base

class TestValidar(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = pathlib.Path(self.tmp.name)
    def tearDown(self):
        self.tmp.cleanup()
    def escrever(self, nome, dados):
        p = self.dir / nome
        p.write_text(dados if isinstance(dados, str) else json.dumps(dados, ensure_ascii=False), encoding="utf-8")
        return p

    def test_arquivo_valido(self):
        self.assertEqual(validar_arquivo(self.escrever("ocidental.json", [frase()]), "ocidental"), [])
    def test_revisada_sem_revisor(self):
        erros = validar_arquivo(self.escrever("ocidental.json", [frase(status="revisada")]), "ocidental")
        self.assertTrue(any("revisado_por" in e for e in erros))
    def test_revisada_com_revisor(self):
        p = self.escrever("ocidental.json", [frase(status="revisada", revisado_por="Fulano")])
        self.assertEqual(validar_arquivo(p, "ocidental"), [])
    def test_prefixo_errado(self):
        erros = validar_arquivo(self.escrever("ocidental.json", [frase(id="or-0001")]), "ocidental")
        self.assertTrue(any("oc-" in e for e in erros))
    def test_registro_invalido(self):
        erros = validar_arquivo(self.escrever("ocidental.json", [frase(registro="neutro")]), "ocidental")
        self.assertTrue(any("registro" in e for e in erros))
    def test_status_invalido(self):
        erros = validar_arquivo(self.escrever("ocidental.json", [frase(status="ok")]), "ocidental")
        self.assertTrue(any("status" in e for e in erros))
    def test_campo_faltando(self):
        f = frase(); del f["hy"]
        erros = validar_arquivo(self.escrever("ocidental.json", [f]), "ocidental")
        self.assertTrue(any("hy" in e for e in erros))
    def test_json_quebrado(self):
        erros = validar_arquivo(self.escrever("ocidental.json", "[{"), "ocidental")
        self.assertEqual(len(erros), 1)
        self.assertIn("ocidental.json", erros[0])
    def test_id_duplicado_entre_arquivos(self):
        self.escrever("ocidental.json", [frase(), frase()])
        self.escrever("oriental.json", [frase(id="or-0001")])
        erros = validar_pasta(self.dir)
        self.assertTrue(any("oc-0001" in e and "repetido" in e for e in erros))
    def test_pasta_valida(self):
        self.escrever("ocidental.json", [frase()])
        self.escrever("oriental.json", [frase(id="or-0001")])
        self.assertEqual(validar_pasta(self.dir), [])
    def test_dados_do_repositorio(self):
        raiz = pathlib.Path(__file__).resolve().parent.parent
        self.assertEqual(validar_pasta(raiz / "dados" / "frases"), [])

if __name__ == "__main__":
    unittest.main()
