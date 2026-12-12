import pathlib
import unittest

RAIZ = pathlib.Path(__file__).resolve().parent.parent


class TestGoogleFallback(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.template = (RAIZ / "src" / "index.template.html").read_text(encoding="utf-8")
        cls.index = (RAIZ / "index.html").read_text(encoding="utf-8")
        cls.readme = (RAIZ / "README.md").read_text(encoding="utf-8")
        cls.design = (RAIZ / "docs" / "design.md").read_text(encoding="utf-8")

    def test_campo_opcional_e_chaves_separadas(self):
        for texto in (self.template, self.index):
            self.assertIn('id="googleApiKey"', texto)
            self.assertIn("Chave do Google Cloud Translation (opcional)", texto)
            self.assertIn('store.get("gtk")', texto)
            self.assertIn('store.set("gtk", $("googleApiKey").value.trim())', texto)
            self.assertIn("Apagar chaves e cache", texto)
            self.assertIn('store.del("gk"); store.del("gtk")', texto)

    def test_api_oficial_sem_rota_nao_oficial(self):
        for texto in (self.template, self.index):
            self.assertIn(
                'fetch("https://translation.googleapis.com/language/translate/v2"',
                texto,
            )
            self.assertIn('"x-goog-api-key": key', texto)
            self.assertNotIn("translate_a/single", texto)
            self.assertNotIn("client=gtx", texto)

    def test_direcoes_google(self):
        for texto in (self.template, self.index):
            self.assertIn('{ source: "hy", target: "pt" }', texto)
            self.assertIn('{ source: "pt", target: "hy" }', texto)
            self.assertIn(
                'body: JSON.stringify({ q: payload.texto, source, target, format: "text" })',
                texto,
            )

    def test_reserva_e_ausencia_de_chave_gemini(self):
        for texto in (self.template, self.index):
            self.assertIn("err.googleFallback = true", texto)
            self.assertIn("status === 429 || status >= 500 || status === 404", texto)
            self.assertIn("err.noGeminiKey = true", texto)
            self.assertIn(
                "if (hasGoogleKey && (e.noGeminiKey || e.googleFallback))",
                texto,
            )
            self.assertIn("const result = await translateWithGoogle(payload);", texto)

    def test_falha_dos_dois_com_erro_amigavel(self):
        for texto in (self.template, self.index):
            self.assertIn(
                "O Gemini e o Google Tradutor não conseguiram traduzir agora.",
                texto,
            )
            self.assertIn('apiError(res.status, data, "Google Tradutor")', texto)
            self.assertNotIn("data.error.message", texto.split("function apiError")[0])

    def test_resultado_google_nao_inventa_diferenciais(self):
        for texto in (self.template, self.index):
            self.assertIn('fonte: "google"', texto)
            self.assertIn('variante_aplicada: "Ajuda do Google Tradutor"', texto)
            self.assertIn('guia_pronuncia_br: ""', texto)
            self.assertIn('transliteracao_padrao: ""', texto)
            self.assertIn("alternativa: {}", texto)
            self.assertIn("notas_contextuais: []", texto)
            self.assertIn(
                "Variante ocidental, pronúncia, transliteração e notas culturais precisam do Gemini ou de revisão nativa.",
                texto,
            )
            self.assertIn("Ajuda do Google Tradutor: tradução base", texto)

    def test_caminho_gemini_preserva_diferenciais(self):
        for texto in (self.template, self.index):
            self.assertIn("const result = await translateWithGemini(enriched);", texto)
            self.assertIn('$("guia").textContent = r.guia_pronuncia_br || "";', texto)
            self.assertIn(
                '$("translit").textContent = r.transliteracao_padrao || "";', texto
            )
            self.assertIn("r.notas_contextuais", texto)
            self.assertIn("r.pontos_incertos", texto)
            self.assertIn("r.alternativa", texto)

    def test_documentacao_da_ajuda_opcional(self):
        for texto in (self.readme, self.design):
            self.assertIn("500 mil caracteres por mês", texto)
            self.assertIn("12/12/2026", texto)
            self.assertIn("chave própria do Google Cloud", texto)
            self.assertIn("rota gratuita não oficial", texto)
        self.assertIn("Ajuda opcional do Google Tradutor", self.readme)
        self.assertIn("Ajuda opcional do Google Tradutor", self.design)


if __name__ == "__main__":
    unittest.main()
