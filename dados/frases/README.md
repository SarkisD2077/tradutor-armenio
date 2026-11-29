# Frases de referência

Frases em armênio com tradução, transliteração e guia de pronúncia, separadas por variante:

- `oriental.json`: armênio oriental (Armênia). Os ids começam com `or-`.
- `ocidental.json`: armênio ocidental (diáspora). Os ids começam com `oc-`.

Elas servem para testar o tradutor e, no futuro, para melhorar o prompt. **Só uma frase revisada por falante nativo vale como referência.**

## Formato de cada frase

| Campo | O que é |
|---|---|
| `id` | `or-0001`, `oc-0001`... sem repetir |
| `pt` | Frase em português |
| `hy` | Frase em armênio, com a pontuação armênia (։ ՞ ՛) |
| `transliteracao` | Transliteração latina |
| `guia_pronuncia_br` | Como um brasileiro lê em voz alta, sílaba tônica em MAIÚSCULAS |
| `registro` | `informal` ou `formal` |
| `status` | `pendente` (ninguém revisou) ou `revisada` |
| `revisado_por` | Nome de quem revisou (obrigatório quando `revisada`) |
| `notas` | Lista de observações (pode ser vazia) |

## Como ajudar sem programar

Não precisa mexer nestes arquivos. Abra uma issue com o formulário **"Revisar ou sugerir frase"** e escreva a frase do seu jeito. Um mantenedor (ou o IAN) passa para o formato.

## Conferir o formato

```
python3 validar_dados.py
```
