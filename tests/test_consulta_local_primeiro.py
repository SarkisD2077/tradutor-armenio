import json
import pathlib
import subprocess
import tempfile
import unittest


RAIZ = pathlib.Path(__file__).resolve().parent.parent


class TestConsultaLocalPrimeiro(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.template = (RAIZ / "src/index.template.html").read_text(encoding="utf-8")
        cls.index_html = (RAIZ / "index.html").read_text(encoding="utf-8")
        cls.readme = (RAIZ / "README.md").read_text(encoding="utf-8")
        cls.design = (RAIZ / "docs/design.md").read_text(encoding="utf-8")
        cls.prompt = (RAIZ / "prompts/system_prompt.xml").read_text(encoding="utf-8")

    def test_ordem_obrigatoria_no_codigo(self):
        inicio = self.template.index("async function translate(payload, onLocalPreview){")
        fim = self.template.index("function show(el, on)")
        corpo = self.template[inicio:fim]
        marcos = [
            "getCachedResult(payload)",
            "directReferenceResult(payload)",
            "loadLexicalIndex()",
            "searchLexical(payload, 6)",
            "directLexicalResult(payload, hits)",
            "onLocalPreview(preview)",
            "translateWithGemini(enriched)",
            "translateWithGoogle(payload)",
        ]
        posicoes = [corpo.index(marco) for marco in marcos]
        self.assertEqual(posicoes, sorted(posicoes))
        self.assertIn("setTimeout(resolve, 400)", corpo)
        for trecho in (
            'id="localPreview"',
            "function showLocalPreview(preview)",
            "antes de Gemini ou Google",
            '"biblioteca-palavras"',
            "tempoLocalMs",
            "significado_en_apoio",
            "busca_por",
        ):
            self.assertIn(trecho, self.template)
            self.assertIn(trecho, self.index_html)
        self.assertIn("significado_en_apoio", self.prompt)
        for texto in (self.readme, self.design):
            self.assertIn("cache local, frase revisada, biblioteca de palavras", texto)
            self.assertIn("antes de qualquer chamada externa", texto)

    def test_previa_pendente_offline_e_busca_portugues(self):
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
  ocidental: []
});
const hitsPendente = searchLexical({texto:"գրքերը", direcao:"hy-to-pt", variante:"oriental"}, 6);
const previa = localPreviewFromHits({texto:"գրքերը", direcao:"hy-to-pt", variante:"oriental"}, hitsPendente, 3);
const offline = offlineLocalResult({texto:"գրքերը", direcao:"hy-to-pt", variante:"oriental"}, previa);
const diretoPendente = directLexicalResult({texto:"գիրք", direcao:"hy-to-pt", variante:"oriental"});
const buscaPtRevisada = searchLexical({texto:"água", direcao:"pt-to-hy", variante:"oriental"}, 6);
const diretoPt = directLexicalResult({texto:"água", direcao:"pt-to-hy", variante:"oriental"}, buscaPtRevisada);
const buscaApoio = searchLexical({texto:"book", direcao:"pt-to-hy", variante:"oriental"}, 6);
const diretoApoio = directLexicalResult({texto:"book", direcao:"pt-to-hy", variante:"oriental"}, buscaApoio);
const contextoFrase = lexicalContextFromHits(searchLexical({texto:"գրքերը ջրի", direcao:"hy-to-pt", variante:"oriental"}, 6));
console.log(JSON.stringify({
  previaFonte: previa.fonte,
  previaTempo: previa.tempoLocalMs,
  previaItem: previa.itens[0],
  offlineFonte: offline.fonte,
  offlineTitulo: offline.tituloTraducao,
  offlineMotivo: offline.pontos_incertos[0].motivo,
  diretoPendente,
  buscaPtPor: buscaPtRevisada[0].buscaPor,
  diretoPtFonte: diretoPt.fonte,
  diretoPtTexto: diretoPt.traducao,
  buscaApoioPor: buscaApoio[0].buscaPor,
  diretoApoio,
  contexto: contextoFrase.map(item => [item.lema, item.busca_por])
}));
'''
        with tempfile.TemporaryDirectory() as pasta:
            arquivo = pathlib.Path(pasta) / "teste-local.js"
            arquivo.write_text(programa, encoding="utf-8")
            resultado = subprocess.run(
                ["node", str(arquivo)], check=True, capture_output=True, text=True
            )
        dados = json.loads(resultado.stdout)
        self.assertEqual(dados["previaFonte"], "biblioteca-palavras")
        self.assertEqual(dados["previaTempo"], 3)
        self.assertEqual(dados["previaItem"]["lema"], "գիրք")
        self.assertEqual(dados["previaItem"]["status"], "pendente")
        self.assertEqual(dados["previaItem"]["significado_en"], "book")
        self.assertEqual(dados["offlineFonte"], "biblioteca-palavras")
        self.assertEqual(dados["offlineTitulo"], "Palavra encontrada")
        self.assertIn("precisa de rede ou de revisão humana", dados["offlineMotivo"])
        self.assertIsNone(dados["diretoPendente"])
        self.assertEqual(dados["buscaPtPor"], "significado_pt")
        self.assertEqual(dados["diretoPtFonte"], "biblioteca-palavras")
        self.assertEqual(dados["diretoPtTexto"], "ջուր")
        self.assertEqual(dados["buscaApoioPor"], "significado_en_apoio")
        self.assertIsNone(dados["diretoApoio"])
        self.assertEqual(
            {tuple(item) for item in dados["contexto"]},
            {("գիրք", "forma"), ("ջուր", "forma")},
        )


if __name__ == "__main__":
    unittest.main()
