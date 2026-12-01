# Design: prioridades, exemplos variados e aviso de incerteza

Data: 2026-12-01. Aprovado pelo usuário na conversa. Base: skills `constraint-specification`, `few-shot-patterns` e `trust-calibration` (`.claude/skills/`).

## Intenção
Reduzir o risco de o modelo puxar o ocidental para o oriental, cobrir os casos que os exemplos não cobriam e dizer ao usuário, só quando for verdade, onde a tradução é incerta.

## Entregas
1. **Prioridades** no prompt: JSON válido > fidelidade à variante > correção > naturalidade > clareza do guia BR.
2. **Exemplos (2 → 4)**, em ordem: oriental pt→hy; ocidental pt→hy; oriental hy→pt (campos de pronúncia vazios); caso difícil em ocidental ("Bora tomar um cafezinho?"), com `pontos_incertos` preenchido. Os novos entram em `dados/frases/` como `pendente`.
3. **Campo `pontos_incertos`**: lista de `{trecho, motivo}`, vazia quando há segurança. Regras: só dúvidas reais, nada genérico. No app, cartão "⚠️ Confira com um nativo" só quando a lista não está vazia.

## Abordagens consideradas
- Lista de trechos incertos (escolhida): concreta e fácil de mostrar.
- Nota de confiança 0–100: precisão falsa; os modelos não são calibrados.
- Só nas notas: a dúvida fica escondida no texto.

## Fora do escopo (vai para o roteiro)
Rubrica de qualidade das traduções; botão "esta tradução está errada?".

## Verificação
Teste que valida os exemplos do prompt (JSON e campos obrigatórios); build; validador; teste no navegador com resposta simulada (cartão aparece com dúvidas e some sem elas).

## Plano
1. Teste dos exemplos do prompt (falha: falta `pontos_incertos`). 2. Prompt: prioridades, regras de incerteza, campos vazios em hy→pt, 4 exemplos; teste passa. 3. App: cartão de incerteza; build; teste no navegador. 4. Frases novas em `dados/frases/`; roteiro. 5. Commit, push da branch, fast-forward da `main`.
