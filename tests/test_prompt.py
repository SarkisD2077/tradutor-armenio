import json, pathlib, unittest
import xml.etree.ElementTree as ET

RAIZ = pathlib.Path(__file__).resolve().parent.parent
CAMPOS = ["idioma_origem", "idioma_destino", "variante_aplicada", "registro", "traducao",
          "transliteracao_padrao", "guia_pronuncia_br", "texto_tts", "alternativa",
          "notas_contextuais", "pontos_incertos"]


def exemplos():
    raiz = ET.parse(RAIZ / "prompts" / "system_prompt.xml").getroot()
    return [(json.loads(e.find("input").text), json.loads(e.find("output").text)) for e in raiz.iter("example")]


class TestPrompt(unittest.TestCase):
    def test_tem_prioridades(self):
        self.assertIsNotNone(ET.parse(RAIZ / "prompts" / "system_prompt.xml").getroot().find("priorities"))

    def test_exemplos_cobrem_os_casos(self):
        ex = exemplos()
        self.assertGreaterEqual(len(ex), 4)
        self.assertTrue(any(i["direcao"] == "hy-to-pt" for i, _ in ex))
        self.assertTrue(any(i["variante"] == "ocidental" for i, _ in ex))
        self.assertTrue(any(o["pontos_incertos"] for _, o in ex), "algum exemplo deve mostrar incerteza")
        self.assertTrue(any(not o["pontos_incertos"] for _, o in ex), "algum exemplo deve ter lista vazia")

    def test_campos_dos_exemplos(self):
        for entrada, saida in exemplos():
            for c in CAMPOS:
                self.assertIn(c, saida, f"{entrada['texto']}: falta {c}")
            self.assertEqual(saida["variante_aplicada"], entrada["variante"])
            for p in saida["pontos_incertos"]:
                self.assertTrue(p.get("trecho") and p.get("motivo"))
            if entrada["direcao"] == "hy-to-pt":
                self.assertEqual(saida["idioma_destino"], "pt-BR")
                for c in ("transliteracao_padrao", "guia_pronuncia_br", "texto_tts"):
                    self.assertEqual(saida[c], "", f"hy-to-pt: {c} deve ficar vazio")


if __name__ == "__main__":
    unittest.main()
