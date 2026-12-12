#!/usr/bin/env python3
"""Importa a fila de conferência para a base de palavras frequentes.

Uso:
  python3 ferramentas/importar_conferencia.py
  python3 ferramentas/importar_conferencia.py --aplicar

Sem --aplicar, só mostra o que mudaria. Item pendente atualiza candidato,
alternativas, confiança e observação, preservando fonte, significado em
inglês e status pendente. Item revisada só entra com revisado_por preenchido:
aí o candidato aprovado vira significado_pt e o status vira revisada.
Nada é apagado da fonte original.
"""
import argparse
import json
import pathlib
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FILA = RAIZ / "dados" / "conferencia" / "correspondencia-300.json"


def carregar(caminho):
    return json.loads(caminho.read_text(encoding="utf-8"))


def importar(aplicar=False):
    fila = carregar(FILA)
    itens_fila = fila.get("itens") if isinstance(fila, dict) else None
    if not isinstance(itens_fila, list):
        raise SystemExit("Fila inválida: falta a lista de itens.")
    por_id = {}
    for item in itens_fila:
        if item.get("id") in por_id:
            raise SystemExit(f"Id repetido na fila: {item.get('id')}")
        por_id[item.get("id")] = item
    resumo = {"pendentes": 0, "revisadas": 0, "ignorados": 0}
    for variante in ("oriental", "ocidental"):
        caminho = RAIZ / "dados" / "palavras" / f"{variante}.json"
        dados = carregar(caminho)
        for palavra in dados["itens"]:
            item = por_id.get(palavra["id"])
            if not item:
                continue
            if item.get("variante") != variante:
                raise SystemExit(f"{palavra['id']}: variante da fila não confere.")
            candidato = str(item.get("candidato_pt") or "").strip()
            if item.get("status") == "revisada":
                if not candidato or not str(item.get("revisado_por") or "").strip():
                    raise SystemExit(f"{palavra['id']}: revisada precisa de candidato e revisado_por.")
                palavra["significado_pt"] = candidato
                palavra["status"] = "revisada"
                palavra["revisado_por"] = item["revisado_por"]
                resumo["revisadas"] += 1
            elif item.get("status") == "pendente":
                palavra["candidato_pt"] = candidato
                palavra["alternativas_pt"] = item.get("alternativas_pt") or []
                palavra["confianca_candidato"] = item.get("confianca") or ""
                palavra["observacao_uso"] = item.get("observacao_uso") or ""
                palavra["status_candidato"] = "pendente"
                if palavra.get("status") != "revisada":
                    palavra["status"] = "pendente"
                resumo["pendentes"] += 1
            else:
                resumo["ignorados"] += 1
        if aplicar:
            caminho.write_text(json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return resumo


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--aplicar", action="store_true", help="grava na base principal")
    args = parser.parse_args()
    resumo = importar(aplicar=args.aplicar)
    modo = "aplicado" if args.aplicar else "simulação, nada gravado"
    print(f"Importação ({modo}): {resumo['pendentes']} pendentes, {resumo['revisadas']} revisadas, {resumo['ignorados']} ignorados.")
    sys.exit(0)
