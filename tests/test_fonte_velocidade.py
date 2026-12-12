import pathlib
import unittest


RAIZ = pathlib.Path(__file__).resolve().parent.parent


class TestFonteVelocidade(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.template = (RAIZ / "src" / "index.template.html").read_text(encoding="utf-8")
        cls.index = (RAIZ / "index.html").read_text(encoding="utf-8")
        cls.readme = (RAIZ / "README.md").read_text(encoding="utf-8")
        cls.design = (RAIZ / "docs" / "design.md").read_text(encoding="utf-8")

    def test_fonte_armenia_local_no_projeto(self):
        for texto in (self.template, self.index):
            self.assertNotIn("fonts.googleapis.com", texto)
            self.assertNotIn("fonts.gstatic.com", texto)
            self.assertIn("@font-face{", texto)
            self.assertIn('src:url("assets/fonts/NotoSansArmenian.ttf")', texto)
            self.assertIn("font-weight:100 900;", texto)
            self.assertIn("font-display:swap;", texto)
            self.assertIn(
                '--font-sans:"Noto Sans Armenian",-apple-system,system-ui,"Segoe UI",Roboto,sans-serif;',
                texto,
            )
            self.assertIn(
                '--font-armenian:"Noto Sans Armenian",-apple-system,system-ui,"Segoe UI",Roboto,sans-serif;',
                texto,
            )
            self.assertIn("font:16px/1.5 var(--font-sans)", texto)
            self.assertIn(".armenian-text{font-family:var(--font-armenian)", texto)
        fonte = RAIZ / "assets" / "fonts" / "NotoSansArmenian.ttf"
        self.assertTrue(fonte.exists())
        self.assertGreater(fonte.stat().st_size, 100000)
        self.assertEqual(fonte.read_bytes()[:4], b"\x00\x01\x00\x00")
        licenca = (RAIZ / "assets" / "fonts" / "OFL.txt").read_text(encoding="utf-8")
        self.assertIn("SIL Open Font License", licenca)
        atribuicao = (RAIZ / "assets" / "fonts" / "ATRIBUICAO.md").read_text(encoding="utf-8")
        self.assertIn("The Noto Project Authors", atribuicao)

    def test_idioma_hy_nos_textos_em_armenio(self):
        for texto in (self.template, self.index):
            self.assertIn(
                '<div class="big armenian-text" id="traducao" lang="hy"></div>',
                texto,
            )
            self.assertIn('id="altTxt" lang="hy"', texto)
            self.assertIn('$("texto").lang = pt ? "pt-BR" : "hy";', texto)
            self.assertIn(
                '$("texto").classList.toggle("armenian-text", !pt);',
                texto,
            )
            self.assertIn('$("traducao").lang = toHy ? "hy" : "pt-BR";', texto)
            self.assertIn(
                '$("traducao").classList.toggle("armenian-text", toHy);',
                texto,
            )
            self.assertIn('$("altTxt").lang = toHy ? "hy" : "pt-BR";', texto)
            self.assertIn(
                '$("altTxt").classList.toggle("armenian-text", toHy);',
                texto,
            )

    def test_raciocinio_baixo_so_nos_modelos_gemini_3(self):
        for texto in (self.template, self.index):
            self.assertIn("function supportsLowThinking(model)", texto)
            self.assertIn("return /^gemini-3(?:[.-]|$)/i.test(model);", texto)
            self.assertIn(
                'config.thinkingConfig = { thinkingLevel: "low" };',
                texto,
            )
            self.assertNotIn('thinkingLevel: "minimal"', texto)
            self.assertIn(
                'const config = { responseMimeType: "application/json", temperature: 0.3 };',
                texto,
            )
            self.assertIn(
                "generationConfig: generationConfig(model, useLowThinking)",
                texto,
            )

    def test_recusa_do_campo_tenta_uma_vez_sem_ele(self):
        for texto in (self.template, self.index):
            self.assertIn("function isThinkingConfigRejected(err)", texto)
            self.assertIn("err.status === 400", texto)
            self.assertIn(
                "return await requestGeminiOnce(key, model, payload, true);",
                texto,
            )
            self.assertIn(
                "if (supportsLowThinking(model) && isThinkingConfigRejected(e))",
                texto,
            )
            self.assertIn(
                "return requestGeminiOnce(key, model, payload, false);",
                texto,
            )

    def test_estado_de_espera_no_botao(self):
        for texto in (self.template, self.index):
            self.assertIn(
                '<button class="go" id="go" aria-busy="false">Traduzir</button>',
                texto,
            )
            self.assertIn('.go[aria-busy="true"]::after', texto)
            self.assertIn(
                '$("go").disabled = true; $("go").setAttribute("aria-busy", "true"); $("go").textContent = "Traduzindo...";',
                texto,
            )
            self.assertIn(
                '$("go").disabled = false; $("go").setAttribute("aria-busy", "false"); $("go").textContent = "Traduzir";',
                texto,
            )

    def test_documentacao_fonte_e_velocidade(self):
        for texto in (self.readme, self.design):
            self.assertIn("Noto Sans Armenian", texto)
            self.assertIn("licença OFL", texto)
            self.assertIn("assets/fonts/NotoSansArmenian.ttf", texto)
            self.assertIn("`low`", texto)
            self.assertIn("temperatura segue em 0.3", texto)
        self.assertIn("## Fonte armênia local, busca rápida e caminho offline", self.readme)
        self.assertIn("Fonte e velocidade:", self.design)


if __name__ == "__main__":
    unittest.main()
