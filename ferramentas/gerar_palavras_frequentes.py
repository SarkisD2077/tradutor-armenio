#!/usr/bin/env python3
"""Gera a base compacta de palavras frequentes a partir de dados baixados.

As fontes são lidas como dados. Nenhum código baixado é executado.
Uso:
  python3 ferramentas/gerar_palavras_frequentes.py \
    --eanc-frequencia /caminho/eanc_wordlist.csv \
    --eanc-analisada /caminho/eanc_wordlist_analyzed.txt \
    --nayiri-lexico /caminho/nayiri-armenian-lexicon.zip \
    --nayiri-corpus /caminho/nayiri-corpus-of-western-armenian.zip
"""
import argparse
import collections
import html
import json
import pathlib
import re
import zipfile

RAIZ = pathlib.Path(__file__).resolve().parent.parent
LIMITE = 2500
CLASSES = {
    "A": "adjetivo", "ADJECTIVE": "adjetivo", "ADV": "advérbio",
    "ADVERB": "advérbio", "CONJ": "conjunção", "CONJUNCTION": "conjunção",
    "DET": "determinante", "DETERMINER": "determinante",
    "INTJ": "interjeição", "INTERJECTION": "interjeição",
    "N": "substantivo", "NOUN": "substantivo", "NUM": "numeral",
    "NUMERAL": "numeral", "PART": "partícula", "PARTICLE": "partícula",
    "POST": "posposição", "ADPOSITION": "adposição",
    "PREP": "preposição", "PREPOSITION": "preposição",
    "PRON": "pronome", "PRONOUN": "pronome", "V": "verbo", "VERB": "verbo",
}
ARMENIO = re.compile(r"^[Ա-Ֆա-ֆև՚՛'’\-]+$")


def limpar_glosa(texto, limite=180):
    texto = re.sub(r"\s+", " ", html.unescape(texto or "")).strip()
    if texto in {"STEM", "."}:
        return ""
    return texto[:limite].rstrip(" ,;")


def gerar_oriental(caminho_frequencia, caminho_analisada):
    frequencia = {}
    with open(caminho_frequencia, encoding="utf-8") as arquivo:
        for posicao, linha in enumerate(arquivo, 1):
            partes = linha.rstrip("\n").split("\t")
            if len(partes) >= 2 and partes[1].isdigit():
                frequencia[partes[0]] = (posicao, int(partes[1]))

    analises = {}
    padrao = re.compile(
        r'<ana l="([^"]*)" gr="([^"]*)"[^>]* gl="([^"]*)" en="([^"]*)"></ana>'
    )
    with open(caminho_analisada, encoding="utf-8") as arquivo:
        for linha in arquivo:
            casamento = re.match(r"<w>(.*)</w>$", linha.strip())
            if not casamento:
                continue
            interno = casamento.group(1)
            forma = re.sub(r"<ana .*?</ana>", "", interno)
            encontradas = [
                tuple(html.unescape(valor) for valor in item.groups())
                for item in padrao.finditer(interno)
            ]
            if forma and encontradas:
                analises[forma] = encontradas

    itens = {}
    for forma, (posicao_forma, contagem) in sorted(
        frequencia.items(), key=lambda item: item[1][0]
    ):
        if posicao_forma > 40000:
            break
        if forma not in analises or not ARMENIO.match(forma):
            continue
        validas = []
        for lema, gramatica, _glosa, ingles in analises[forma]:
            classe_fonte = gramatica.split(",")[0]
            if (
                not ARMENIO.match(lema)
                or classe_fonte in {"PN", "X"}
                or "topn" in gramatica
                or "abbr" in gramatica
            ):
                continue
            validas.append((lema, classe_fonte, ingles))
        if not validas:
            continue
        parcela = contagem / len(validas)
        for lema, classe_fonte, ingles in validas:
            chave = (lema.lower(), classe_fonte)
            item = itens.setdefault(
                chave,
                {
                    "lema": lema,
                    "classe_fonte": classe_fonte,
                    "contagem": 0.0,
                    "formas_contagem": collections.Counter(),
                    "primeira_posicao_forma": posicao_forma,
                    "significado_en": limpar_glosa(ingles),
                },
            )
            item["contagem"] += parcela
            item["formas_contagem"][forma] += parcela
            if not item["significado_en"]:
                item["significado_en"] = limpar_glosa(ingles)

    ordenados = sorted(itens.values(), key=lambda item: -item["contagem"])[:LIMITE]
    resultado = []
    for posicao, item in enumerate(ordenados, 1):
        formas = [item["lema"]]
        for forma, _contagem in item["formas_contagem"].most_common():
            if forma not in formas:
                formas.append(forma)
            if len(formas) >= 10:
                break
        resultado.append(
            {
                "id": f"or-pal-{posicao:04d}",
                "posicao": posicao,
                "lema": item["lema"],
                "formas": formas,
                "classe": CLASSES.get(item["classe_fonte"], item["classe_fonte"].lower()),
                "classe_fonte": item["classe_fonte"],
                "significado_en": item["significado_en"],
                "significado_pt": "",
                "transliteracao": "",
                "status": "pendente",
                "fonte": "eanc-uniparser",
                "ortografia": "oriental literária, predominantemente reformada",
                "contagem_estimada": round(item["contagem"]),
                "primeira_posicao_forma": item["primeira_posicao_forma"],
            }
        )
    return resultado


def gerar_ocidental(caminho_lexico, caminho_corpus):
    anotados = collections.Counter()
    superficies = collections.Counter()
    with zipfile.ZipFile(caminho_corpus) as arquivo_zip:
        for nome in arquivo_zip.namelist():
            if not (nome.startswith("data-store/") and nome.endswith(".txt")):
                continue
            texto = arquivo_zip.read(nome).decode("utf-8", "ignore")
            if "BEGIN_DOCUMENT_CONTENT" not in texto:
                continue
            corpo = texto.split("BEGIN_DOCUMENT_CONTENT", 1)[1]
            for _superficie, lema in re.findall(
                r"\[\[(.+?)\s*>>>\s*([^\]]+)\]\]", corpo
            ):
                lema = lema.strip().split("@")[0].strip().lower()
                if lema and lema != ".":
                    anotados[lema] += 1
            limpo = re.sub(r"\[\[(.+?)\s*>>>[^\]]+\]\]", r"\1", corpo)
            for token in re.findall(r"[Ա-Ֆա-ֆև՚՛']+", limpo.lower()):
                superficies[token] += 1

    with zipfile.ZipFile(caminho_lexico) as arquivo_zip:
        nome_json = next(
            nome for nome in arquivo_zip.namelist() if nome.endswith(".json")
        )
        lexico = json.load(arquivo_zip.open(nome_json))

    forma_para_lexemas = collections.defaultdict(set)
    lexemas = {}
    for lexema in lexico["lexemes"]:
        lexemas[lexema["lexemeId"]] = lexema
        for lema in lexema["lemmas"]:
            forma_para_lexemas[lema["lemmaString"].lower()].add(lexema["lexemeId"])
            for forma in lema["wordForms"]:
                texto = forma["s"].lower().strip()
                if " " not in texto:
                    forma_para_lexemas[texto].add(lexema["lexemeId"])

    pontuacao = collections.Counter()
    formas_observadas = collections.defaultdict(collections.Counter)
    for forma, contagem in superficies.items():
        ids = forma_para_lexemas.get(forma, ())
        for identificador in ids:
            pontuacao[identificador] += contagem / len(ids)
            formas_observadas[identificador][forma] += contagem
    for lema, contagem in anotados.items():
        ids = forma_para_lexemas.get(lema, ())
        for identificador in ids:
            pontuacao[identificador] += contagem / len(ids)

    ordenados = sorted(pontuacao.items(), key=lambda item: -item[1])[:LIMITE]
    resultado = []
    for posicao, (identificador, pontos) in enumerate(ordenados, 1):
        lexema = lexemas[identificador]
        descricao = lexema.get("description", "")
        casamento = re.search(r"\((.*)\)\s*$", descricao)
        significado_en = limpar_glosa(casamento.group(1) if casamento else "")
        lemas = []
        classes_fonte = []
        formas_lexico = []
        for lema in lexema["lemmas"]:
            if lema["lemmaString"] not in lemas:
                lemas.append(lema["lemmaString"])
            if lema["partOfSpeech"] not in classes_fonte:
                classes_fonte.append(lema["partOfSpeech"])
            for forma in lema["wordForms"]:
                texto = forma["s"].strip()
                if " " not in texto and texto not in formas_lexico:
                    formas_lexico.append(texto)
        formas = list(lemas)
        for forma, _contagem in formas_observadas[identificador].most_common():
            if forma not in formas:
                formas.append(forma)
        for forma in formas_lexico:
            if len(formas) >= 12:
                break
            if forma not in formas:
                formas.append(forma)
        classe_fonte = classes_fonte[0] if classes_fonte else ""
        resultado.append(
            {
                "id": f"oc-pal-{posicao:04d}",
                "posicao": posicao,
                "lema": lemas[0],
                "lemas_alternativos": lemas[1:],
                "formas": formas[:12],
                "classe": CLASSES.get(classe_fonte, classe_fonte.lower()),
                "classe_fonte": classe_fonte,
                "classes_fonte": classes_fonte,
                "significado_en": significado_en,
                "significado_pt": "",
                "transliteracao": "",
                "status": "pendente",
                "fonte": "nayiri-lexico-corpus",
                "ortografia": "ocidental tradicional",
                "contagem_estimada": round(pontos),
                "lexema_fonte": identificador,
            }
        )
    return resultado


def gravar(variante, itens, metadados):
    destino = RAIZ / "dados" / "palavras" / f"{variante}.json"
    destino.parent.mkdir(parents=True, exist_ok=True)
    conteudo = {"metadados": metadados, "itens": itens}
    destino.write_text(
        json.dumps(conteudo, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    print(variante, len(itens), destino.stat().st_size, "bytes")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--eanc-frequencia", required=True)
    parser.add_argument("--eanc-analisada", required=True)
    parser.add_argument("--nayiri-lexico", required=True)
    parser.add_argument("--nayiri-corpus", required=True)
    args = parser.parse_args()

    oriental = gerar_oriental(args.eanc_frequencia, args.eanc_analisada)
    ocidental = gerar_ocidental(args.nayiri_lexico, args.nayiri_corpus)
    gravar(
        "oriental",
        oriental,
        {
            "variante": "oriental",
            "ortografia": "oriental literária, predominantemente reformada",
            "coleta": "2026-12-12",
            "fonte": "Eastern Armenian National Corpus, lista de frequência e análises do repositório uniparser-grammar-eastern-armenian",
            "licenca_dados": "MIT",
            "metodo": "Formas entre as 40 mil mais frequentes foram agrupadas por lema e classe. Contagem de forma ambígua foi dividida entre as análises válidas. Nomes próprios, topônimos e abreviaturas foram excluídos.",
            "significado_pt": "vazio e pendente de revisão humana",
        },
    )
    gravar(
        "ocidental",
        ocidental,
        {
            "variante": "ocidental",
            "ortografia": "ocidental tradicional",
            "coleta": "2026-12-12",
            "fonte": "Nayiri Armenian Lexicon 2026-04-25-v3 e Corpus of Western Armenian 2026-07-02-v3",
            "licenca_dados": "CC BY 4.0",
            "metodo": "Lexemas do Nayiri foram ordenados por ocorrências de formas e lemas anotados no corpus ocidental. Contagem de forma ambígua foi dividida entre os lexemas possíveis. Formas com várias palavras não entraram no índice de token único.",
            "significado_pt": "vazio e pendente de revisão humana",
        },
    )


if __name__ == "__main__":
    main()
