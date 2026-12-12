# Tradutor Armênio 🇧🇷 ⇄ 🇦🇲

**Tradutor Português (BR) ⇄ Armênio, oriental e ocidental, feito para a diáspora.** Mostra a tradução, a transliteração, um guia de pronúncia pensado para brasileiros e notas culturais.

## Por que este projeto existe

Muitas famílias armênio-brasileiras perderam a língua em duas ou três gerações. O **armênio ocidental**, a língua da diáspora e de quem chegou ao Brasil, é considerado uma língua ameaçada, e quase nenhuma ferramenta o trata com cuidado: a maioria só conhece o oriental, falado na Armênia.

E há uma perda que dói mais: cartas, certidões e registros de igreja dos avós guardados em gavetas, que ninguém da família consegue mais ler.

Este projeto quer ajudar nas duas coisas:

1. **Hoje:** um tradutor que respeita a variante ocidental e ensina o brasileiro a pronunciar.
2. **No futuro:** ler e traduzir **documentos antigos de família** (veja o [roteiro](docs/roadmap.md)).

## O que o app faz hoje

- Traduz nos dois sentidos, escolhendo **oriental (Armênia)** ou **ocidental (diáspora)** e o tom (informal ou formal).
- **Como falar:** guia de pronúncia para brasileiros, com a sílaba tônica em MAIÚSCULAS (ex.: *Pa-RI luis*).
- **Transliteração** latina, uma **alternativa** (mais formal, plural etc.) e **notas culturais**.
- **⚠️ Confira com um nativo:** quando a IA tem dúvida sobre um trecho, ela avisa onde e por quê.
- Botão de áudio quando o aparelho tem voz em armênio.

Exemplo, em ocidental:

| | |
|---|---|
| Português | Bom dia! Eu te amo muito. |
| Armênio | Բարի լոյս։ Քեզ շատ կը սիրեմ։ |
| Como falar | Pa-RI luis. Kez chad gâ si-REM. |

> ⚠️ As traduções são feitas por IA e podem conter erros. Peça a revisão de um falante nativo antes de usar em algo importante. Ajudar nessa revisão é a melhor forma de contribuir (veja abaixo).

## Como usar

1. Abra o `index.html` no navegador.
2. Toque em ⚙️ e cole sua chave da API do Gemini (https://aistudio.google.com/apikey). A chave fica só no seu aparelho.
3. Se quiser uma ajuda de reserva, cole também sua chave própria do Google Cloud Translation. Ela é opcional, fica só no seu aparelho e é separada da chave do Gemini.
4. Escolha a direção, a variante e o tom, digite a frase e toque em **Traduzir**.

## Ajuda opcional do Google Tradutor

O Gemini continua sendo o caminho principal e completo, com variante oriental ou ocidental, tom, guia de pronúncia para brasileiros, transliteração, alternativa, notas culturais e aviso de dúvida.

A chave do Google Cloud Translation é uma ajuda opcional de reserva. Ela entra quando o Gemini falha por modelo, limite, instabilidade ou resposta inválida, e também quando não há chave do Gemini mas há chave do Google. Nesse caso o app mostra só a tradução base, marcada como ajuda do Google Tradutor, sem inventar variante ocidental, pronúncia, transliteração ou notas culturais.

A API oficial do Google Cloud Translation tinha camada gratuita de 500 mil caracteres por mês conferida em 12/12/2026. Para usar a ajuda, cada pessoa precisa de chave própria do Google Cloud, com a API de tradução ativada no projeto dela. O app não usa rota gratuita não oficial.

## Conheça o IAN

O **IAN** é o agente de IA do projeto (o nome termina em *-ian*, como os sobrenomes armênios). Ele responde a quem contribui, confere correções e organiza as frases sugeridas, mas **nunca decide sozinho**: quem aprova é sempre uma pessoa. Saiba mais em [docs/ian.md](docs/ian.md).

## Como ajudar

**Você não precisa saber programar.** Quem fala armênio, sobretudo o ocidental, é quem mais pode ajudar:

- 📝 **[Corrija uma tradução](https://github.com/SarkisD2077/tradutor-armenio/issues/new?template=correcao-traducao.yml)** que saiu errada ou estranha.
- ✅ **[Revise ou sugira uma frase](https://github.com/SarkisD2077/tradutor-armenio/issues/new?template=frase.yml)** da lista de referência ou do dia a dia.
- 📜 **Futuramente:** ajude a testar a leitura de documentos antigos, sempre com autorização da família e sem publicar dados pessoais.

Os formulários estão em português e foram feitos para quem não programa. O passo a passo está no [guia de contribuição](CONTRIBUTING.md). Nunca cole chave de API, senha, documento de família ou dado pessoal numa issue pública.

## Apoie o projeto

Este projeto é mantido por um criador da diáspora armênia no Brasil. O arquivo de financiamento já aponta para o perfil de SarkisD2077 no GitHub Sponsors. O botão de apoio aparece quando o cadastro for aprovado e o recurso for ligado nas configurações do repositório. O apoio pagará custos de IA e hospedagem e acelerará o [roteiro](docs/roadmap.md).

## Estrutura

| Caminho | O que é |
|---|---|
| `index.html` | App pronto (gerado pelo `build.py`) |
| `src/index.template.html` | Interface e lógica |
| `prompts/system_prompt.xml` | Prompt de sistema, o "motor" do tradutor |
| `build.py` | Junta prompt, template e índice local de frases no `index.html` |
| `dados/frases/` | Frases de referência por variante |
| `dados/palavras/` | Palavras frequentes por variante, índice compacto, atribuição e licenças dos dados |
| `dados/conferencia/` | Fila de conferência de correspondência das 300 palavras mais frequentes de cada variante |
| `dados/padroes/` | Padrões curtos de construção de frases por intenção e variante |
| `docs/construcao-frases.md` | Guia de estrutura de frases em oriental e ocidental |
| `ferramentas/gerar_palavras_frequentes.py` | Geração reproduzível da base de palavras a partir das fontes baixadas como dados |
| `assets/fonts/` | Fonte armênia local, licença OFL e atribuição |
| `sw.js`, `manifest.webmanifest` | Preparação offline do app, da fonte e do índice embutido |
| `validar_dados.py`, `tests/` | Conferência do formato das frases e das palavras frequentes |
| `docs/` | Roteiro, IAN e decisões de design |

## Licença

Código aberto sob a licença MIT. Você pode usar, copiar, modificar e distribuir o projeto, mantendo o aviso de direitos autorais e o texto da licença. Veja [LICENSE](LICENSE).

As skills guardadas em `.claude/skills/` vieram de outra coleção e mantêm a licença e a atribuição próprias naquela pasta.

## Fonte armênia local, busca rápida e caminho offline

A interface usa Noto Sans Armenian instalada no projeto, em `assets/fonts/NotoSansArmenian.ttf`, com licença OFL e atribuição na mesma pasta. A fonte é referência local do app e carrega sem depender do Google Fonts. Os textos em armênio recebem destaque tipográfico e marcação de idioma `hy`.

A busca local usa as frases de `dados/frases/` embutidas no app durante a construção. A recuperação é determinística, sem embeddings em nuvem e sem custo, com normalização de texto, tokens e pontuação no estilo BM25. Só frase com status revisada responde direto sem API em acerto exato ou quase exato. Frase pendente nunca vira resposta direta como se fosse revisada. Para frase nova, até 3 referências próximas vão como contexto curto ao Gemini, com status de revisão marcado.

Traduções já feitas ficam em cache local no aparelho, até 100 itens, com chave por direção, variante, tom e texto normalizado. Repetição responde na hora e funciona sem rede. Nas configurações dá para apagar o cache local e também apagar chaves e cache juntos.

O caminho offline está preparado com manifesto e service worker versionado. Depois da primeira visita em endereço seguro, app, fonte local e índice embutido ficam guardados no aparelho. Sem rede, cache, frase revisada, palavra revisada e acerto pendente da biblioteca local respondem no aparelho. Tradução nova completa sem rede continua fora do escopo por enquanto e pede conexão para Gemini ou ajuda do Google.

Privacidade: busca local e cache ficam no aparelho. Texto novo só sai do aparelho quando vai para a API oficial configurada pela pessoa, Gemini ou Google Cloud Translation. Chaves continuam salvas só no aparelho.

Nos modelos Gemini 3, a tradução pede nível de raciocínio `low` para responder mais rápido em frases curtas. Se a API recusar esse campo, o app tenta uma vez sem ele antes de usar qualquer reserva. A temperatura segue em 0.3 para manter baixa variação na tradução e no JSON de saída.

## Palavras frequentes na busca local

A base lexical tem 2.500 itens orientais e 2.500 itens ocidentais. Ela foi preparada para responder rápido sem carregar centenas de milhares de palavras no app. O arquivo `dados/palavras/indice.json` é compacto, carrega separado depois da abertura e entra no guardado offline depois da primeira visita em endereço seguro.

No oriental, a seleção veio da frequência e das análises do Eastern Armenian National Corpus no repositório `uniparser-grammar-eastern-armenian`, sob licença MIT. Formas frequentes foram agrupadas por lema e classe, com contagem dividida quando uma forma tinha mais de uma análise válida. A ortografia marcada é oriental literária, predominantemente reformada.

No ocidental, a seleção veio do Nayiri Armenian Lexicon e do Corpus of Western Armenian, ambos de Serouj Ourishian sob CC BY 4.0, com apoio registrado da Fundação Calouste Gulbenkian. Os lexemas foram ordenados pelas ocorrências no corpus ocidental e a ortografia marcada é ocidental tradicional. Oriental e ocidental ficam separados.

As fontes trazem significado em inglês para a maior parte dos itens. Esse significado é apoio interno de contexto e não é tradução em português. Nesta primeira base, `significado_pt` ficou vazio e todo item ficou pendente de revisão humana. Por isso palavra isolada pendente ainda não encerra sem API quando há rede. A consulta busca primeiro no aparelho, nesta ordem: cache local, frase revisada, biblioteca de palavras frequentes, Gemini e só depois ajuda oficial do Google como reserva. Acerto local aparece na tela imediatamente, antes de qualquer chamada externa, com origem e tempo local. Palavra isolada pendente mostra palavra, variante, classe e significado de apoio marcado como pendente, e segue para o Gemini completar em português. Sem rede, o acerto local fica visível e o app avisa que a tradução completa precisa de rede ou revisão. Em frase nova, até 6 palavras encontradas vão como contexto lexical curto ao Gemini, com lema, forma encontrada, classe, significado em inglês, status e fonte. Entrada em português busca primeiro em significado em português revisado quando existir. Enquanto esse campo estiver pendente, termo de apoio em inglês só ajuda a localizar candidato e nunca é apresentado como português. Quando houver significado em português revisado, a palavra isolada responde direto sem API.

Atribuição completa, método, limites e licenças dos dados estão em `dados/palavras/ATRIBUICAO.md`. O código segue MIT e os dados mantêm as licenças próprias.

## Correspondência de palavras e construção de frases

O trabalho central agora é conferir correspondência entre palavra armênia e palavra em português, e depois montar frase com sentido segundo a estrutura da língua, sem traduzir palavra por palavra.

A fila em `dados/conferencia/correspondencia-300.json` e `dados/conferencia/correspondencia-300.csv` traz as 300 palavras mais frequentes de cada variante, com lema, forma frequente, classe, significado em inglês da fonte, candidato em português brasileiro, alternativas, confiança, observação de uso e status pendente. Nada está marcado como revisado. Dúvida e polissemia ficam visíveis para quem revisa.

Na base principal, os primeiros 300 itens de cada variante ganharam candidato em português marcado como pendente. O campo `significado_pt` continua vazio até revisão humana. Por isso candidato pendente ajuda a busca local e o contexto ao Gemini, mas não responde direto sem API. Resposta direta continua só para item revisado com significado em português e nome de quem revisou.

Para importar depois, `ferramentas/importar_conferencia.py` simula por padrão e só grava com `--aplicar`. Item pendente atualiza candidato sem apagar fonte nem significado em inglês. Item revisado só entra com `revisado_por` preenchido.

O guia `docs/construcao-frases.md` separa oriental e ocidental e cobre ordem flexível, foco, sujeito omitido, adjetivo, posse, artigo definido como sufixo, casos, posposições, negação, pergunta, presente, passado, futuro, imperativo, querer, poder, oração relativa e conectores. Padrões curtos por intenção ficam em `dados/padroes/frases.json`, embutidos no app e recuperados localmente como contexto ao Gemini, sempre marcados como pendentes até revisão nativa.
