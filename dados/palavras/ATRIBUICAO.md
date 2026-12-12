# Atribuição dos dados de palavras frequentes

Coleta e seleção feitas em 12/12/2026 para a base local do Tradutor Armênio. Os arquivos `oriental.json` e `ocidental.json` são seleções modificadas e resumidas das fontes abaixo. O código do projeto segue sob licença MIT. Os dados mantêm as licenças próprias indicadas nesta página.

## Armênio oriental

Fonte: Eastern Armenian National Corpus, lista de frequência de formas e lista analisada do repositório `timarkh/uniparser-grammar-eastern-armenian`, arquivo `wordlists/eanc_wordlist.csv` e arquivo `wordlists/eanc_wordlist_analyzed.txt`.

Licença dos dados: MIT. O aviso completo está em `licencas/MIT-uniparser-eastern-armenian.txt`.

Titulares indicados na licença: Timofey Arkhangelskiy, Alexei Fedorenko, Victoria Khurshudyan, Alexey Polyakov, Dmitri Levonian e outros contribuidores.

Seleção feita pelo projeto: formas entre as 40 mil mais frequentes foram agrupadas por lema e classe. Contagem de forma ambígua foi dividida entre as análises válidas. Nomes próprios, topônimos e abreviaturas foram excluídos. O resultado tem 2.500 itens em ortografia oriental literária, predominantemente reformada. Algumas formas tradicionais registradas no corpus podem aparecer entre as formas de um lema e ficam marcadas pela ortografia do item e pelo método descrito nos metadados.

## Armênio ocidental

Fontes: *Nayiri Armenian Lexicon* © Serouj Ourishian. Licensed under CC BY 4.0. *Nayiri Armenian Text Corpus* © Serouj Ourishian. Licensed under CC BY 4.0.

Versões usadas: Nayiri Armenian Lexicon 2026-04-25-v3, com 7.500 lexemas, 8.547 lemas e 1.597.297 formas em armênio ocidental de ortografia tradicional. Corpus of Western Armenian 2026-07-02-v3, com 396 documentos e 170.723 tokens segundo a página da fonte.

Licença dos dados: Creative Commons Attribution 4.0 International, CC BY 4.0. O texto legal está em `licencas/CC-BY-4.0.txt`.

Apoio registrado pela fonte: o desenho, a criação e a publicação aberta do Nayiri Armenian Lexicon tiveram apoio da Fundação Calouste Gulbenkian. O mesmo apoio é registrado para o Corpus of Western Armenian.

Seleção feita pelo projeto: lexemas foram ordenados por ocorrências de formas e lemas anotados no corpus ocidental. Contagem de forma ambígua foi dividida entre os lexemas possíveis. Formas com várias palavras não entraram no índice de token único. O resultado tem 2.500 itens em ortografia ocidental tradicional. Esta seleção foi modificada pelo Tradutor Armênio. Nenhum endosso do Nayiri Institute ou de Serouj Ourishian é sugerido.

## Significado em português e revisão humana

As fontes usadas trazem significado em inglês para a maior parte dos itens. Elas não foram tratadas como fonte de tradução em português. Por isso `significado_pt` ficou vazio e `status` ficou pendente em todos os itens desta primeira base.

Significado em inglês é apoio interno para contexto lexical. Ele não é tradução em português e não deve ser mostrado como tradução revisada. Palavra isolada só responde direto sem API quando houver significado em português revisado por pessoa ou fonte bilíngue confiável marcada no dado.

## Arquivos

| Caminho | Uso |
|---|---|
| `oriental.json` | Seleção oriental legível, com metadados e 2.500 itens |
| `ocidental.json` | Seleção ocidental legível, com metadados e 2.500 itens |
| `indice.json` | Índice compacto gerado por `build.py`, carregado pelo app sem travar a abertura e guardado para uso offline depois da primeira visita |
| `licencas/` | Textos de licença dos dados |
