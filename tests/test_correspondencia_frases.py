import csv
import json
import pathlib
import unittest

RAIZ = pathlib.Path(__file__).resolve().parent.parent


def carregar(caminho):
    return json.loads((RAIZ / caminho).read_text(encoding="utf-8"))


class CorrespondenciaTest(unittest.TestCase):
    def test_fila_tem_300_por_variante_e_tudo_pendente(self):
        fila = carregar("dados/conferencia/correspondencia-300.json")["itens"]
        self.assertEqual(len(fila), 600)
        for variante in ("oriental", "ocidental"):
            itens = [i for i in fila if i["variante"] == variante]
            self.assertEqual(len(itens), 300)
            self.assertEqual([i["posicao"] for i in itens], list(range(1, 301)))
        self.assertTrue(all(i["status"] == "pendente" for i in fila))
        self.assertTrue(all(not i["revisado_por"] for i in fila))
        self.assertTrue(all(i["candidato_pt"].strip() for i in fila))
        self.assertTrue(all(i["confianca"] in {"alta", "media", "baixa"} for i in fila))

    def test_csv_facil_de_revisar(self):
        caminho = RAIZ / "dados" / "conferencia" / "correspondencia-300.csv"
        with caminho.open(encoding="utf-8", newline="") as arquivo:
            linhas = list(csv.DictReader(arquivo))
        self.assertEqual(len(linhas), 600)
        self.assertIn("candidato_pt", linhas[0])
        self.assertIn("observacao_uso", linhas[0])

    def test_base_principal_candidato_pendente_sem_resposta_direta(self):
        for variante in ("oriental", "ocidental"):
            itens = carregar(f"dados/palavras/{variante}.json")["itens"]
            primeiros = itens[:300]
            self.assertTrue(all(i["candidato_pt"] for i in primeiros))
            self.assertTrue(all(i["status_candidato"] == "pendente" for i in primeiros))
            self.assertTrue(all(i["status"] == "pendente" for i in primeiros))
            self.assertTrue(all(not i["significado_pt"] for i in primeiros))

    def test_padroes_por_variante_pendentes(self):
        padroes = carregar("dados/padroes/frases.json")["padroes"]
        self.assertEqual(len(padroes), 28)
        for variante in ("oriental", "ocidental"):
            self.assertEqual(len([p for p in padroes if p["variante"] == variante]), 14)
        self.assertTrue(all(p["status"] == "pendente" for p in padroes))
        intencoes = {p["intencao"] for p in padroes}
        for esperada in ("apresentação", "posse", "lugar", "querer", "ir", "comer", "falar", "pergunta", "negação"):
            self.assertIn(esperada, intencoes)

    def test_prompt_logica_de_frase_sem_mistura(self):
        prompt = (RAIZ / "prompts" / "system_prompt.xml").read_text(encoding="utf-8")
        for trecho in (
            "Monte a frase pelo sentido, nunca palavra por palavra",
            "quem faz ou de quem se fala",
            "Proibido misturar presente oriental",
            "presente ocidental com կը",
            "padroesFrase",
            "candidato em português",
        ):
            self.assertIn(trecho, prompt)

    def test_app_recupera_padroes_e_candidato(self):
        template = (RAIZ / "src" / "index.template.html").read_text(encoding="utf-8")
        for trecho in (
            "PADROES_FRASE",
            "searchSentencePatterns",
            "padroesFrase: searchSentencePatterns(payload, 3)",
            "significado_pt_candidato",
            "candidato em português, pendente de revisão",
        ):
            self.assertIn(trecho, template)
        # Resposta direta continua exigindo revisada com significado em português.
        self.assertIn('best.item.status !== "revisada" || !best.item.significado_pt', template)

    def test_guia_cobre_estrutura(self):
        guia = (RAIZ / "docs" / "construcao-frases.md").read_text(encoding="utf-8")
        for trecho in (
            "sujeito, objeto e verbo",
            "Sujeito omitido",
            "Adjetivo antes do substantivo",
            "Possuidor antes do possuído",
            "Artigo definido como sufixo",
            "Casos e funções",
            "Posposições",
            "sinal sobre o foco",
            "Presente com forma em «ում»",
            "Presente com partícula «կը»",
            "Fontes consultadas",
            "pendentes de revisão nativa",
        ):
            self.assertIn(trecho, guia)


if __name__ == "__main__":
    unittest.main()
