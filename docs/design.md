# Design: Tradutor Armênio (protótipo)

Data: 2026-11-29. Aprovado pelo usuário na conversa.

## Intenção
Brasileiros digitam uma frase e recebem tradução natural PT-BR ↔ armênio, com transliteração, guia de pronúncia, alternativa de registro e notas culturais.

## Metas
- Protótipo testável no celular, usando o prompt de sistema do usuário sem alterações.
- Resultado em cards legíveis; botão de áudio quando houver voz hy-AM.

## Fora do escopo (por ora)
Histórico, login, offline, servidor, TTS em nuvem.

## Anti-metas
Expor chave de API em código publicado; apresentar tradução de IA como revisada.

## Abordagens consideradas
1. **Página estática com chave do usuário (escolhida):** mais rápida, sem backend; chave só no aparelho.
2. Next.js + API route no Vercel: chave protegida, mais trabalho. Fica como próximo passo.
3. PWA instalável: depende de servir por HTTPS; fica para depois.

## Decisões
- Motor: Gemini (`gemini-2.5-flash` por padrão, configurável), `responseMimeType: application/json`.
- Entrada: JSON `{texto, direcao, variante, tom?}`; `tom` omitido quando "automático".
- Prompt versionado em `prompts/` e embutido por `build.py`.
- Áudio: `speechSynthesis` com voz `hy*`; mensagem clara quando ausente.
