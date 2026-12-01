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
3. Escolha a direção, a variante e o tom, digite a frase e toque em **Traduzir**.

## Conheça o IAN

O **IAN** é o agente de IA do projeto (o nome termina em *-ian*, como os sobrenomes armênios). Ele responde a quem contribui, confere correções e organiza as frases sugeridas, mas **nunca decide sozinho**: quem aprova é sempre uma pessoa. Saiba mais em [docs/ian.md](docs/ian.md).

## Como ajudar

**Você não precisa saber programar.** Quem fala armênio, sobretudo o ocidental, é quem mais pode ajudar:

- 📝 **Corrija uma tradução** que saiu errada ou estranha.
- ✅ **Revise frases** da lista de referência ou sugira frases do dia a dia.
- 📜 **Futuramente:** compartilhe fotos de documentos antigos (com autorização da família) para testes.

Tudo isso é feito abrindo uma issue com um formulário em português. O passo a passo está no [guia de contribuição](CONTRIBUTING.md).

## Apoie o projeto

Este projeto é mantido por um criador armênio-brasileiro. Se ele for útil para você ou para sua família, considere apoiar pelo [GitHub Sponsors](https://github.com/sponsors/SarkisD2077). O apoio paga os custos de IA e hospedagem e acelera o [roteiro](docs/roadmap.md).

## Estrutura

| Caminho | O que é |
|---|---|
| `index.html` | App pronto (gerado pelo `build.py`) |
| `src/index.template.html` | Interface e lógica |
| `prompts/system_prompt.xml` | Prompt de sistema, o "motor" do tradutor |
| `build.py` | Junta o prompt e o template no `index.html` |
| `dados/frases/` | Frases de referência por variante |
| `validar_dados.py`, `tests/` | Conferência do formato das frases |
| `docs/` | Roteiro, IAN e decisões de design |

## Licença

Todos os direitos reservados. Veja [LICENSE](LICENSE).
