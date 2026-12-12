#!/usr/bin/env python3
"""Gera index.html e o índice lexical compacto carregado pelo app."""
import json
import pathlib

root = pathlib.Path(__file__).parent
prompt = (root / "prompts" / "system_prompt.xml").read_text(encoding="utf-8").strip()
tpl = (root / "src" / "index.template.html").read_text(encoding="utf-8")

frases = []
for variante in ("oriental", "ocidental"):
    caminho = root / "dados" / "frases" / f"{variante}.json"
    for frase in json.loads(caminho.read_text(encoding="utf-8")):
        item = dict(frase)
        item["variante"] = variante
        frases.append(item)

# O índice lexical fica em arquivo local separado para não travar a abertura.
# Cada item usa tupla compacta:
# lema, formas, classe, significado_en, significado_pt, status, fonte,
# ortografia, posicao, contagem_estimada, candidato_pt,
# alternativas_pt, confianca_candidato.
indice_palavras = {"versao": 1}
for variante in ("oriental", "ocidental"):
    caminho = root / "dados" / "palavras" / f"{variante}.json"
    dados = json.loads(caminho.read_text(encoding="utf-8"))
    indice_palavras[variante] = [
        [
            item["lema"],
            item["formas"],
            item["classe"],
            item["significado_en"],
            item["significado_pt"],
            item["status"],
            item["fonte"],
            item["ortografia"],
            item["posicao"],
            item["contagem_estimada"],
            item.get("candidato_pt", ""),
            item.get("alternativas_pt", []),
            item.get("confianca_candidato", ""),
        ]
        for item in dados["itens"]
    ]

caminho_indice = root / "dados" / "palavras" / "indice.json"
caminho_indice.write_text(
    json.dumps(indice_palavras, ensure_ascii=False, separators=(",", ":")) + "\n",
    encoding="utf-8",
)


def literal_js(valor):
    # json.dumps gera literal JS válido; escapa "</" para não fechar a tag script.
    return json.dumps(valor, ensure_ascii=False).replace("</", "<\\/")


padroes = json.loads((root / "dados" / "padroes" / "frases.json").read_text(encoding="utf-8"))["padroes"]
html = tpl.replace("__SYSTEM_PROMPT__", literal_js(prompt))
html = html.replace("__PADROES_FRASE__", literal_js(padroes))
html = html.replace("__FRASES_REFERENCIA__", literal_js(frases))
(root / "index.html").write_text(html, encoding="utf-8")
print("index.html gerado:", (root / "index.html").stat().st_size, "bytes")
print("frases embutidas:", len(frases))
print("padrões de frase embutidos:", len(padroes))
print(
    "índice lexical gerado:",
    caminho_indice.stat().st_size,
    "bytes;",
    len(indice_palavras["oriental"]),
    "orientais e",
    len(indice_palavras["ocidental"]),
    "ocidentais",
)
