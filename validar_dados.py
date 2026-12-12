#!/usr/bin/env python3
"""Confere frases e palavras frequentes. Uso: python3 validar_dados.py"""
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


CAMPOS_PALAVRA = [
    "id", "posicao", "lema", "formas", "classe", "classe_fonte",
    "significado_en", "significado_pt", "transliteracao", "status",
    "fonte", "ortografia", "contagem_estimada",
]
FONTES_PALAVRA = {
    "oriental": "eanc-uniparser",
    "ocidental": "nayiri-lexico-corpus",
}
ORTOGRAFIAS_PALAVRA = {
    "oriental": "oriental literária, predominantemente reformada",
    "ocidental": "ocidental tradicional",
}


def validar_palavras(pasta: pathlib.Path) -> list[str]:
    erros, vistos = [], set()
    for variante, prefixo in PREFIXOS.items():
        caminho = pasta / f"{variante}.json"
        dados, erro = _carregar(caminho)
        if erro:
            erros.append(erro); continue
        if not isinstance(dados, dict) or not isinstance(dados.get("itens"), list):
            erros.append(f"{caminho.name}: deve ter metadados e lista de itens"); continue
        metadados = dados.get("metadados") or {}
        if metadados.get("variante") != variante:
            erros.append(f"{caminho.name}: metadados com variante errada")
        if metadados.get("ortografia") != ORTOGRAFIAS_PALAVRA[variante]:
            erros.append(f"{caminho.name}: ortografia dos metadados não confere")
        itens = dados["itens"]
        if len(itens) > 2500:
            erros.append(f"{caminho.name}: base passou de 2500 itens")
        for i, item in enumerate(itens, 1):
            onde = f"{caminho.name}, palavra {i}"
            if not isinstance(item, dict):
                erros.append(f"{onde}: cada palavra deve ser um objeto"); continue
            for campo in CAMPOS_PALAVRA:
                if campo not in item:
                    erros.append(f"{onde}: falta o campo '{campo}'")
            if item.get("posicao") != i:
                erros.append(f"{onde}: posição deve ser {i}")
            esperado = f"{prefixo}pal-{i:04d}"
            if item.get("id") != esperado:
                erros.append(f"{onde}: id deve ser {esperado}")
            if item.get("id") in vistos:
                erros.append(f"{onde}: id repetido")
            vistos.add(item.get("id"))
            if not str(item.get("lema", "")).strip():
                erros.append(f"{onde}: lema vazio")
            formas = item.get("formas")
            if not isinstance(formas, list) or not formas or len(formas) > 12:
                erros.append(f"{onde}: formas deve ter de 1 a 12 itens")
            elif item.get("lema") not in formas:
                erros.append(f"{onde}: lema deve estar nas formas")
            if item.get("status") not in STATUS:
                erros.append(f"{onde}: status deve ser pendente ou revisada")
            if item.get("status") == "revisada" and not item.get("significado_pt"):
                erros.append(f"{onde}: palavra revisada precisa de significado em português")
            if item.get("fonte") != FONTES_PALAVRA[variante]:
                erros.append(f"{onde}: fonte não confere com a variante")
            if item.get("ortografia") != ORTOGRAFIAS_PALAVRA[variante]:
                erros.append(f"{onde}: ortografia não confere com a variante")
            if not isinstance(item.get("contagem_estimada"), int):
                erros.append(f"{onde}: contagem estimada deve ser número inteiro")
    return erros


if __name__ == "__main__":
    raiz = pathlib.Path(__file__).parent
    erros = validar_pasta(raiz / "dados" / "frases")
    erros += validar_palavras(raiz / "dados" / "palavras")
    for e in erros:
        print("ERRO:", e)
    print("Frases OK." if not erros else f"{len(erros)} erro(s).")
    if not erros:
        print("Palavras frequentes OK.")
    sys.exit(1 if erros else 0)
