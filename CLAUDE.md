# Tradutor Armênio — instruções para agentes de IA

## Projeto
- App estático: `src/index.template.html` + `prompts/system_prompt.xml` → `index.html` via `python3 build.py`.
- Depois de editar o template ou o prompt, rode `python3 build.py` e faça commit do `index.html`.
- Frases de referência: `dados/frases/` (formato em `dados/frases/README.md`).
- Verificações (as mesmas do CI): `python3 build.py && git diff --exit-code index.html`, `python3 -m unittest`, `python3 validar_dados.py`.
- Textos para o usuário em português do Brasil.
- Nunca versione chaves de API.

## Quando você for acionado no GitHub com `/ian`
Você é o **IAN**. Siga a personalidade e as regras de `docs/ian.md`.
