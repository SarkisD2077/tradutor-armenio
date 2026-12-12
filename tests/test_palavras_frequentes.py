import gzip
import json
import pathlib
import subprocess
import tempfile
import unittest


RAIZ = pathlib.Path(__file__).resolve().parent.parent


class TestPalavrasFrequentes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.template = (RAIZ / "src/index.template.html").read_text(encoding="utf-8")
        cls.index_html = (RAIZ / "index.html").read_text(encoding="utf-8")
        cls.prompt = (RAIZ / "prompts/system_prompt.xml").read_text(encoding="utf-8")
        cls.sw = (RAIZ / "sw.js").read_text(encoding="utf-8")
        cls.dados = {
            variante: json.loads(
                (RAIZ / "dados/palavras" / f"{variante}.json").read_text(encoding="utf-8")
            )
            for variante in ("oriental", "ocidental")
        }
        cls.indice = json.loads(
            (RAIZ / "dados/palavras/indice.json").read_text(encoding="utf-8")
        )

    def test_contagens_variantes_e_pendencia(self):
        esperado = {
            "oriental": ("eanc-uniparser", "oriental literária, predominantemente reformada"),
            "ocidental": ("nayiri-lexico-corpus", "ocidental tradicional"),
        }
        for variante, (fonte, ortografia) in esperado.items():
            itens = self.dados[variante]["itens"]
            self.assertEqual(len(itens), 2500)
            self.assertEqual(len(self.indice[variante]), 2500)
            self.assertEqual(self.dados[variante]["metadados"]["variante"], variante)
            self.assertTrue(all(item["fonte"] == fonte for item in itens))
            self.assertTrue(all(item["ortografia"] == ortografia for item in itens))
            self.assertTrue(all(item["status"] == "pendente" for item in itens))
            self.assertTrue(all(item["significado_pt"] == "" for item in itens))
            self.assertGreater(sum(bool(item["significado_en"]) for item in itens), 2300)

    def test_tamanho_e_carregamento_separado(self):
        caminho = RAIZ / "dados/palavras/indice.json"
        self.assertLess(caminho.stat().st_size, 1_800_000)
        self.assertLess(len(gzip.compress(caminho.read_bytes(), compresslevel=9)), 350_000)
        self.assertLess((RAIZ / "index.html").stat().st_size, 80_000)
        for trecho in (
            'fetch("dados/palavras/indice.json"',
            "function buildLexicalIndex",
            "function searchLexical",
            "function lexicalContext",
            "function directLexicalResult",
            "referenciasLexicais: lexicalContextFromHits(hits)",
            'best.item.status !== "revisada"',
            "requestIdleCallback",
        ):
            self.assertIn(trecho, self.template)
            self.assertIn(trecho, self.index_html)
        self.assertIn("referenciasLexicais", self.prompt)
        self.assertIn('"./dados/palavras/indice.json"', self.sw)
        self.assertIn('const CACHE_VERSION = "tradutor-armenio-v2";', self.sw)

    def test_licencas_e_atribuicao(self):
        atribuicao = (RAIZ / "dados/palavras/ATRIBUICAO.md").read_text(encoding="utf-8")
        for trecho in (
            "Eastern Armenian National Corpus",
            "Timofey Arkhangelskiy",
            "Nayiri Armenian Lexicon",
            "Serouj Ourishian",
            "CC BY 4.0",
            "Fundação Calouste Gulbenkian",
            "significado_pt",
            "pendente",
        ):
            self.assertIn(trecho, atribuicao)
        self.assertIn(
            "Permission is hereby granted",
            (RAIZ / "dados/palavras/licencas/MIT-uniparser-eastern-armenian.txt").read_text(
                encoding="utf-8"
            ),
        )
        self.assertIn(
            "Attribution 4.0 International",
            (RAIZ / "dados/palavras/licencas/CC-BY-4.0.txt").read_text(encoding="utf-8"),
        )

    def test_busca_forma_contexto_e_sem_direto_pendente(self):
        inicio = self.template.index("const CACHE_KEY")
        fim = self.template.index("function renderDir()")
        codigo = self.template[inicio:fim]
        programa = r'''
const memoria = new Map();
const store = {
  get(k){ return memoria.get(k) || ""; },
  set(k,v){ memoria.set(k,String(v)); },
  del(k){ memoria.delete(k); }
};
const FRASES_REFERENCIA = [];
''' + codigo + r'''
LEXICAL_INDEX = buildLexicalIndex({
  oriental: [
    ["գիրք", ["գիրք", "գրքերը"], "substantivo", "book", "", "pendente", "eanc-uniparser", "oriental literária, predominantemente reformada", 311, 35272],
    ["ջուր", ["ջուր", "ջրի"], "substantivo", "water", "água", "revisada", "eanc-uniparser", "oriental literária, predominantemente reformada", 278, 38725]
  ],
  ocidental: [
    ["գիրք", ["գիրք", "գրքերու"], "substantivo", "book", "", "pendente", "nayiri-lexico-corpus", "ocidental tradicional", 123, 170]
  ]
});
const contextoOriental = lexicalContext({texto:"գրքերը ջրի", direcao:"hy-to-pt", variante:"oriental"});
const contextoOcidental = lexicalContext({texto:"գրքերու", direcao:"hy-to-pt", variante:"ocidental"});
const diretoPendente = directLexicalResult({texto:"գիրք", direcao:"hy-to-pt", variante:"oriental"});
const diretoRevisado = directLexicalResult({texto:"ջրի", direcao:"hy-to-pt", variante:"oriental"});
const diretoPt = directLexicalResult({texto:"água", direcao:"pt-to-hy", variante:"oriental"});
console.log(JSON.stringify({
  contextoOriental: contextoOriental.map(item => item.lema),
  contextoOcidental: contextoOcidental.map(item => item.ortografia),
  diretoPendente,
  diretoRevisado: diretoRevisado && diretoRevisado.traducao,
  diretoPt: diretoPt && diretoPt.traducao,
  limite: searchLexical({texto:"գրքերը ջրի գիրք ջուր", direcao:"hy-to-pt", variante:"oriental"}, 1).length
}));
'''
        with tempfile.TemporaryDirectory() as pasta:
            arquivo = pathlib.Path(pasta) / "teste-palavras.js"
            arquivo.write_text(programa, encoding="utf-8")
            resultado = subprocess.run(
                ["node", str(arquivo)], check=True, capture_output=True, text=True
            )
        dados = json.loads(resultado.stdout)
        self.assertEqual(set(dados["contextoOriental"]), {"գիրք", "ջուր"})
        self.assertEqual(dados["contextoOcidental"], ["ocidental tradicional"])
        self.assertIsNone(dados["diretoPendente"])
        self.assertEqual(dados["diretoRevisado"], "água")
        self.assertEqual(dados["diretoPt"], "ջուր")
        self.assertEqual(dados["limite"], 1)

    def test_formas_frequentes_reais_presentes(self):
        oriental = {item["lema"]: item for item in self.dados["oriental"]["itens"]}
        ocidental = {item["lema"]: item for item in self.dados["ocidental"]["itens"]}
        self.assertIn("գրքերը", oriental["գիրք"]["formas"])
        self.assertIn("ջրի", oriental["ջուր"]["formas"])
        self.assertIn("գրքերու", ocidental["գիրք"]["formas"])
        self.assertEqual(ocidental["գիրք"]["significado_en"], "book")


if __name__ == "__main__":
    unittest.main()
