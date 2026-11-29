#!/usr/bin/env python3
"""Confere o formato das frases em dados/frases/. Uso: python3 validar_dados.py"""
import json, pathlib, sys

PREFIXOS = {"oriental": "or-", "ocidental": "oc-"}
CAMPOS = ["id", "pt", "hy", "transliteracao", "guia_pronuncia_br", "registro", "status", "revisado_por", "notas"]
REGISTROS = {"informal", "formal"}
STATUS = {"pendente", "revisada"}


def _carregar(caminho):
    try:
        return json.loads(caminho.read_text(encoding="utf-8")), None
    except (OSError, json.JSONDecodeError) as e:
        return None, f"{caminho.name}: não foi possível ler o JSON ({e})"


def validar_arquivo(caminho: pathlib.Path, variante: str) -> list[str]:
    dados, erro = _carregar(caminho)
    if erro:
        return [erro]
    if not isinstance(dados, list):
        return [f"{caminho.name}: o arquivo deve ser uma lista de frases"]
    erros, prefixo = [], PREFIXOS[variante]
    for i, f in enumerate(dados, 1):
        onde = f"{caminho.name}, frase {i} ({f.get('id', 'sem id') if isinstance(f, dict) else '?'})"
        if not isinstance(f, dict):
            erros.append(f"{onde}: cada frase deve ser um objeto"); continue
        for c in CAMPOS:
            if c not in f:
                erros.append(f"{onde}: falta o campo '{c}'")
        if not str(f.get("id", "")).startswith(prefixo):
            erros.append(f"{onde}: o id deve começar com '{prefixo}' em {variante}")
        for c in ("pt", "hy"):
            if c in f and not (isinstance(f[c], str) and f[c].strip()):
                erros.append(f"{onde}: '{c}' não pode ficar vazio")
        if "registro" in f and f["registro"] not in REGISTROS:
            erros.append(f"{onde}: registro deve ser informal ou formal")
        if "status" in f and f["status"] not in STATUS:
            erros.append(f"{onde}: status deve ser pendente ou revisada")
        if f.get("status") == "revisada" and not f.get("revisado_por"):
            erros.append(f"{onde}: frase revisada precisa de 'revisado_por'")
        if "notas" in f and not isinstance(f["notas"], list):
            erros.append(f"{onde}: 'notas' deve ser uma lista")
    return erros


def validar_pasta(pasta: pathlib.Path) -> list[str]:
    erros, vistos = [], {}
    for variante in PREFIXOS:
        caminho = pasta / f"{variante}.json"
        if not caminho.exists():
            erros.append(f"{caminho.name}: arquivo não encontrado"); continue
        erros += validar_arquivo(caminho, variante)
        dados, erro = _carregar(caminho)
        if erro or not isinstance(dados, list):
            continue
        for f in dados:
            fid = f.get("id") if isinstance(f, dict) else None
            if fid in vistos:
                erros.append(f"{caminho.name}: id {fid} repetido (já usado em {vistos[fid]})")
            elif fid:
                vistos[fid] = caminho.name
    return erros


if __name__ == "__main__":
    erros = validar_pasta(pathlib.Path(__file__).parent / "dados" / "frases")
    for e in erros:
        print("ERRO:", e)
    print("Frases OK." if not erros else f"{len(erros)} erro(s).")
    sys.exit(1 if erros else 0)
