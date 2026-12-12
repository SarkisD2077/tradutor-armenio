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
            if item.get("status") == "revisada" and not item.get("revisado_por"):
                erros.append(f"{onde}: palavra revisada precisa de revisado_por")
            if "candidato_pt" in item and not isinstance(item.get("candidato_pt"), str):
                erros.append(f"{onde}: candidato_pt deve ser texto")
            if "alternativas_pt" in item and not isinstance(item.get("alternativas_pt"), list):
                erros.append(f"{onde}: alternativas_pt deve ser lista")
            if item.get("confianca_candidato") not in (None, "", "alta", "media", "baixa"):
                erros.append(f"{onde}: confiança do candidato deve ser alta, media ou baixa")
            if item.get("status_candidato") not in (None, "", "pendente", "revisada"):
                erros.append(f"{onde}: status do candidato deve ser pendente ou revisada")
            if item.get("candidato_pt") and item.get("status") != "revisada" and item.get("status_candidato") != "pendente":
                erros.append(f"{onde}: candidato sem revisão precisa de status_candidato pendente")
            if item.get("fonte") != FONTES_PALAVRA[variante]:
                erros.append(f"{onde}: fonte não confere com a variante")
            if item.get("ortografia") != ORTOGRAFIAS_PALAVRA[variante]:
                erros.append(f"{onde}: ortografia não confere com a variante")
            if not isinstance(item.get("contagem_estimada"), int):
                erros.append(f"{onde}: contagem estimada deve ser número inteiro")
    return erros


CONFIANCAS = {"alta", "media", "baixa"}
CAMPOS_FILA = ["id", "variante", "posicao", "lema", "forma_frequente", "classe", "significado_en", "candidato_pt", "alternativas_pt", "confianca", "observacao_uso", "status", "revisado_por", "fonte"]


def validar_conferencia(pasta: pathlib.Path) -> list[str]:
    caminho = pasta / "correspondencia-300.json"
    if not caminho.exists():
        return ["correspondencia-300.json: arquivo não encontrado"]
    dados, erro = _carregar(caminho)
    if erro:
        return [erro]
    itens = dados.get("itens") if isinstance(dados, dict) else None
    if not isinstance(itens, list):
        return ["correspondencia-300.json: deve ter lista de itens"]
    erros, vistos = [], set()
    contagem = {"oriental": 0, "ocidental": 0}
    for i, item in enumerate(itens, 1):
        onde = f"correspondencia-300.json, item {i}"
        if not isinstance(item, dict):
            erros.append(f"{onde}: cada item deve ser objeto"); continue
        for campo in CAMPOS_FILA:
            if campo not in item:
                erros.append(f"{onde}: falta o campo '{campo}'")
        if item.get("id") in vistos:
            erros.append(f"{onde}: id repetido")
        vistos.add(item.get("id"))
        variante = item.get("variante")
        if variante not in contagem:
            erros.append(f"{onde}: variante deve ser oriental ou ocidental")
        else:
            contagem[variante] += 1
            if not str(item.get("id", "")).startswith(PREFIXOS[variante]):
                erros.append(f"{onde}: id não confere com a variante")
        if not isinstance(item.get("posicao"), int) or not 1 <= item.get("posicao", 0) <= 300:
            erros.append(f"{onde}: posição deve ficar entre 1 e 300")
        if not str(item.get("candidato_pt", "")).strip():
            erros.append(f"{onde}: candidato em português vazio")
        if not isinstance(item.get("alternativas_pt"), list):
            erros.append(f"{onde}: alternativas_pt deve ser lista")
        if item.get("confianca") not in CONFIANCAS:
            erros.append(f"{onde}: confiança deve ser alta, media ou baixa")
        if item.get("status") not in STATUS:
            erros.append(f"{onde}: status deve ser pendente ou revisada")
        if item.get("status") == "revisada" and not item.get("revisado_por"):
            erros.append(f"{onde}: item revisado precisa de revisado_por")
    for variante, total in contagem.items():
        if total != 300:
            erros.append(f"correspondencia-300.json: {variante} deve ter 300 itens, tem {total}")
    return erros


def validar_padroes(pasta: pathlib.Path) -> list[str]:
    caminho = pasta / "frases.json"
    if not caminho.exists():
        return ["frases.json de padrões: arquivo não encontrado"]
    dados, erro = _carregar(caminho)
    if erro:
        return [erro]
    padroes = dados.get("padroes") if isinstance(dados, dict) else None
    if not isinstance(padroes, list) or not padroes:
        return ["frases.json de padrões: deve ter lista de padrões"]
    erros, vistos = [], set()
    contagem = {"oriental": 0, "ocidental": 0}
    for i, padrao in enumerate(padroes, 1):
        onde = f"padrões de frase, item {i}"
        if not isinstance(padrao, dict):
            erros.append(f"{onde}: cada padrão deve ser objeto"); continue
        for campo in ("id", "variante", "intencao", "estrutura", "exemplo_pt", "exemplo_hy", "status"):
            if not str(padrao.get(campo, "")).strip():
                erros.append(f"{onde}: campo '{campo}' vazio")
        if padrao.get("id") in vistos:
            erros.append(f"{onde}: id repetido")
        vistos.add(padrao.get("id"))
        if padrao.get("variante") in contagem:
            contagem[padrao["variante"]] += 1
        else:
            erros.append(f"{onde}: variante deve ser oriental ou ocidental")
        if padrao.get("status") not in STATUS:
            erros.append(f"{onde}: status deve ser pendente ou revisada")
        if padrao.get("status") == "revisada" and not padrao.get("revisado_por"):
            erros.append(f"{onde}: padrão revisado precisa de revisado_por")
    if contagem["oriental"] != contagem["ocidental"]:
        erros.append("padrões de frase: oriental e ocidental devem ter a mesma contagem")
    return erros


if __name__ == "__main__":
    raiz = pathlib.Path(__file__).parent
    erros = validar_pasta(raiz / "dados" / "frases")
    erros += validar_palavras(raiz / "dados" / "palavras")
    erros += validar_conferencia(raiz / "dados" / "conferencia")
    erros += validar_padroes(raiz / "dados" / "padroes")
    for e in erros:
        print("ERRO:", e)
    print("Frases OK." if not erros else f"{len(erros)} erro(s).")
    if not erros:
        print("Palavras frequentes OK.")
        print("Conferência e padrões de frase OK.")
    sys.exit(1 if erros else 0)
