import json
import pathlib
import subprocess
import tempfile
import unittest


RAIZ = pathlib.Path(__file__).resolve().parent.parent


class TestRagFonteLocal(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.template = (RAIZ / "src" / "index.template.html").read_text(encoding="utf-8")
        cls.index = (RAIZ / "index.html").read_text(encoding="utf-8")
        cls.readme = (RAIZ / "README.md").read_text(encoding="utf-8")
        cls.design = (RAIZ / "docs" / "design.md").read_text(encoding="utf-8")
        cls.build = (RAIZ / "build.py").read_text(encoding="utf-8")
        cls.sw = (RAIZ / "sw.js").read_text(encoding="utf-8")
        cls.manifest = json.loads((RAIZ / "manifest.webmanifest").read_text(encoding="utf-8"))

    def test_fonte_local_e_licenca(self):
        fonte = RAIZ / "assets" / "fonts" / "NotoSansArmenian.ttf"
        self.assertTrue(fonte.exists())
        self.assertEqual(fonte.stat().st_size, 221936)
        self.assertEqual(fonte.read_bytes()[:4], b"\x00\x01\x00\x00")
        for texto in (self.template, self.index):
            self.assertIn('@font-face{', texto)
            self.assertIn('url("assets/fonts/NotoSansArmenian.ttf")', texto)
            self.assertIn("font-display:swap;", texto)
            self.assertNotIn("fonts.googleapis.com", texto)
        self.assertIn("SIL Open Font License", (RAIZ / "assets/fonts/OFL.txt").read_text(encoding="utf-8"))
        self.assertIn("0870908d", (RAIZ / "assets/fonts/ATRIBUICAO.md").read_text(encoding="utf-8"))

    def test_indice_embutido_na_construcao(self):
        self.assertIn("__FRASES_REFERENCIA__", self.template)
        self.assertIn("dados", self.build)
        self.assertIn("frases embutidas", self.build)
        for trecho in ("or-0001", "oc-0001", '"variante": "oriental"', '"variante": "ocidental"', '"status": "pendente"'):
            self.assertIn(trecho, self.index)

    def test_busca_cache_e_revisao_no_codigo(self):
        for trecho in (
            "function normalizeText",
            "function searchReferences",
            "function referenceContext",
            "function directReferenceResult",
            'best.doc.status !== "revisada"',
            "const CACHE_LIMIT = 100;",
            "function getCachedResult",
            "function saveCachedResult",
            "function clearTranslationCache",
            'id="cacheClear"',
            "referencias: referenceContext(payload)",
            '"frase-revisada"',
            '"cache": "Cache local deste aparelho.',
        ):
            self.assertIn(trecho, self.template)
            self.assertIn(trecho, self.index)

    def test_offline_preparado_sem_cache_de_api(self):
        self.assertEqual(self.manifest["name"], "Tradutor Armênio")
        self.assertEqual(self.manifest["display"], "standalone")
        for trecho in (
            'const CACHE_VERSION = "tradutor-armenio-v1";',
            '"./index.html"',
            '"./assets/fonts/NotoSansArmenian.ttf"',
            "url.origin !== self.location.origin",
            "caches.delete(key)",
            'request.mode === "navigate"',
        ):
            self.assertIn(trecho, self.sw)
        self.assertIn('navigator.serviceWorker.register("sw.js")', self.template)
        self.assertTrue((RAIZ / "assets/icon.svg").exists())

    def test_comportamento_busca_direta_pendente_contexto_e_cache(self):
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
const FRASES_REFERENCIA = [
  {id:"oc-rev", variante:"ocidental", registro:"informal", status:"revisada", revisado_por:"Nativa", pt:"Bom dia, tudo bem?", hy:"Բարի լոյս, ինչպէս ես։", transliteracao:"Pari luys, inchpes es?", guia_pronuncia_br:"Pa-RI luis, in-TCHPÊS ês?"},
  {id:"oc-pen", variante:"ocidental", registro:"informal", status:"pendente", revisado_por:null, pt:"Boa noite, tudo bem?", hy:"Բարի գիշեր, ինչպէս ես։", transliteracao:"Pari kisher", guia_pronuncia_br:"Pa-RI qui-CHER"},
  {id:"or-rev", variante:"oriental", registro:"formal", status:"revisada", revisado_por:"Nativo", pt:"Bom dia, tudo bem?", hy:"Բարև ձեզ", transliteracao:"Barev dzez", guia_pronuncia_br:"Ba-REV dzez"}
];
''' + codigo + r'''
const direto = directReferenceResult({texto:"bom dia tudo bem", direcao:"pt-to-hy", variante:"ocidental", tom:"informal"});
const pendente = directReferenceResult({texto:"Boa noite, tudo bem?", direcao:"pt-to-hy", variante:"ocidental", tom:"informal"});
const contexto = referenceContext({texto:"bom dia amigo", direcao:"pt-to-hy", variante:"ocidental", tom:"informal"});
const inverso = directReferenceResult({texto:"Բարի լոյս ինչպէս ես", direcao:"hy-to-pt", variante:"ocidental"});
saveCachedResult({texto:"Obrigado!", direcao:"pt-to-hy", variante:"oriental"}, {fonte:"gemini", traducao:"Շնորհակալություն"});
const cache = getCachedResult({texto:"obrigado", direcao:"pt-to-hy", variante:"oriental"});
for (let i = 0; i < 105; i++) {
  saveCachedResult({texto:"frase " + i, direcao:"pt-to-hy", variante:"oriental"}, {fonte:"gemini", traducao:"x" + i});
}
console.log(JSON.stringify({
  diretoFonte: direto && direto.fonte,
  diretoTexto: direto && direto.traducao,
  pendenteDireto: pendente,
  contextoIds: contexto.map(item => item.id),
  contextoStatus: contexto.map(item => item.status),
  inversoTexto: inverso && inverso.traducao,
  cacheFonte: cache && cache.fonte,
  cacheTexto: cache && cache.traducao,
  cacheTamanho: readCache().length
}));
'''
        with tempfile.TemporaryDirectory() as pasta:
            arquivo = pathlib.Path(pasta) / "teste-rag.js"
            arquivo.write_text(programa, encoding="utf-8")
            resultado = subprocess.run(
                ["node", str(arquivo)],
                check=True,
                capture_output=True,
                text=True,
            )
        dados = json.loads(resultado.stdout)
        self.assertEqual(dados["diretoFonte"], "frase-revisada")
        self.assertIn("Բարի լոյս", dados["diretoTexto"])
        self.assertIsNone(dados["pendenteDireto"])
        self.assertIn("oc-rev", dados["contextoIds"])
        self.assertNotIn("or-rev", dados["contextoIds"])
        self.assertIn("pendente", dados["contextoStatus"])
        self.assertEqual(dados["inversoTexto"], "Bom dia, tudo bem?")
        self.assertEqual(dados["cacheFonte"], "cache")
        self.assertEqual(dados["cacheTamanho"], 100)

    def test_documentacao(self):
        for texto in (self.readme, self.design):
            for trecho in (
                "NotoSansArmenian.ttf",
                "licença OFL",
                "BM25",
                "status revisada",
                "cache local",
                "service worker",
                "Tradução nova",
            ):
                self.assertIn(trecho, texto)


if __name__ == "__main__":
    unittest.main()
