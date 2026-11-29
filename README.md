# Tradutor Armênio

Protótipo web de tradutor **Português (BR) ↔ Armênio** (oriental e ocidental), com transliteração, guia de pronúncia para brasileiros, alternativa de registro e notas culturais. O motor é o prompt de sistema em `prompts/system_prompt.xml`, executado pelo Gemini.

## Como usar

1. Abra `index.html` no navegador (ou publique a pasta no Vercel/GitHub Pages).
2. Toque em ⚙️ e cole sua chave da API do Gemini (https://aistudio.google.com/apikey). A chave fica só no `localStorage` do aparelho.
3. Escolha a direção, a variante e o tom, digite a frase e toque em **Traduzir**.

## Estrutura

- `prompts/system_prompt.xml`: prompt de sistema (fonte da verdade).
- `src/index.template.html`: interface e lógica.
- `build.py`: embute o prompt no template e gera `index.html`. Rode `python3 build.py` após editar o prompt ou o template.
- `docs/design.md`: decisões de design e próximos passos.

## Limitações do protótipo

- A chave da API é digitada pelo usuário (sem servidor). Não publique uma chave dentro do código.
- O botão de áudio usa a voz `hy-AM` do navegador, que muitos aparelhos (inclusive iPhone) não têm.
- Sem histórico, login ou modo offline.
- Traduções de IA em armênio exigem revisão de falante nativo antes de uso em contextos importantes.

## Próximos passos sugeridos

1. API route (Vercel) para proteger a chave e aplicar limite de uso.
2. TTS do Google Cloud (`hy-AM`) ou OpenAI TTS usando o campo `texto_tts`.
3. Validação do JSON com schema e testes com um conjunto de frases revisadas por nativo.
4. Histórico/favoritos e PWA instalável.

## Apoie o projeto

Este projeto é mantido por um criador armênio-brasileiro, com foco também no armênio ocidental, língua da diáspora considerada ameaçada. Se ele for útil para você, considere apoiar pelo [GitHub Sponsors](https://github.com/sponsors/SarkisD2077).
