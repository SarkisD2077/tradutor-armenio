#!/usr/bin/env python3
"""Gera index.html embutindo o prompt e o índice local de frases no template."""
import json, pathlib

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

def literal_js(valor):
    # json.dumps gera literal JS válido; escapa "</" para não fechar a tag script.
    return json.dumps(valor, ensure_ascii=False).replace("</", "<\\/")

html = tpl.replace("__SYSTEM_PROMPT__", literal_js(prompt))
html = html.replace("__FRASES_REFERENCIA__", literal_js(frases))
(root / "index.html").write_text(html, encoding="utf-8")
print("index.html gerado:", (root / "index.html").stat().st_size, "bytes")
print("frases embutidas:", len(frases))
