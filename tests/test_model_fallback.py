import pathlib
import unittest

RAIZ = pathlib.Path(__file__).resolve().parent.parent


class TestModelFallback(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.template = (RAIZ / "src" / "index.template.html").read_text(encoding="utf-8")
        cls.index = (RAIZ / "index.html").read_text(encoding="utf-8")
        cls.design = (RAIZ / "docs" / "design.md").read_text(encoding="utf-8")

    def test_modelo_padrao_e_recuperacao(self):
        for texto in (self.template, self.index):
            self.assertIn('placeholder="gemini-3.8-flash"', texto)
            self.assertIn('const DEFAULT_MODEL = "gemini-3.8-flash";', texto)
            self.assertIn('const FALLBACK_MODEL = "gemini-3.5-flash-lite";', texto)
            self.assertIn(
                'const RETIRED_MODELS = new Set(["gemini-2.5-flash", "gemini-3.1-flash"]);',
                texto,
            )
            self.assertNotIn('const DEFAULT_MODEL = "gemini-2.5-flash";', texto)
            self.assertNotIn('placeholder="gemini-2.5-flash"', texto)
            self.assertIn("return model && !RETIRED_MODELS.has(model) ? model : \"\";", texto)
            self.assertIn("const candidates = [...new Set([model, DEFAULT_MODEL, FALLBACK_MODEL])];", texto)
            self.assertIn("for (const candidate of candidates)", texto)
            self.assertIn("if (candidate !== model) correctSavedModel(candidate);", texto)
            self.assertIn("if (!isModelNotFound(e)) throw e;", texto)
            self.assertIn('store.set("gm", model);', texto)

    def test_design_registra_padrao_e_cadeia(self):
        self.assertIn("`gemini-3.8-flash` por padrão", self.design)
        self.assertIn("`gemini-3.5-flash-lite`", self.design)
        self.assertIn("`gemini-2.5-flash`", self.design)
        self.assertIn("`gemini-3.1-flash`", self.design)

    def test_erro_cru_da_api_nao_vai_para_tela(self):
        for texto in (self.template, self.index):
            self.assertNotIn('throw new Error((data.error && data.error.message)', texto)
            self.assertIn("e.userFacing", texto)
            self.assertIn("Não consegui concluir a tradução agora.", texto)

    def test_chave_nao_e_apagada_na_recuperacao(self):
        inicio = self.template.index("async function translateWithGemini")
        fim = self.template.index("function show", inicio)
        trecho = self.template[inicio:fim]
        self.assertNotIn('store.del("gk")', trecho)
        self.assertNotIn('store.set("gk"', trecho)


if __name__ == "__main__":
    unittest.main()
