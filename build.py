#!/usr/bin/env python3
"""Gera index.html embutindo prompts/system_prompt.xml no template."""
import json, pathlib

root = pathlib.Path(__file__).parent
prompt = (root / "prompts" / "system_prompt.xml").read_text(encoding="utf-8").strip()
tpl = (root / "src" / "index.template.html").read_text(encoding="utf-8")
# json.dumps gera literal JS válido; escapa "</" para não fechar a tag <script>
literal = json.dumps(prompt, ensure_ascii=False).replace("</", "<\\/")
(root / "index.html").write_text(tpl.replace("__SYSTEM_PROMPT__", literal), encoding="utf-8")
print("index.html gerado:", (root / "index.html").stat().st_size, "bytes")
