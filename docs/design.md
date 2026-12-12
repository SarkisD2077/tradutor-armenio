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
- Motor: Gemini (`gemini-3.8-flash` por padrão, configurável), `responseMimeType: application/json`. Modelos salvos aposentados conhecidos (`gemini-2.5-flash` e `gemini-3.1-flash`) são corrigidos para o padrão antes da chamada, preservando a chave do usuário. Se um modelo responder como não encontrado, a recuperação tenta uma vez o padrão e depois uma vez `gemini-3.5-flash-lite`, salvando o modelo que funcionar, sem repetir tentativas.
- Entrada: JSON `{texto, direcao, variante, tom?}`; `tom` omitido quando "automático".
- Prompt versionado em `prompts/` e embutido por `build.py`.
- Áudio: `speechSynthesis` com voz `hy*`; mensagem clara quando ausente.
- Ajuda opcional do Google Tradutor: campo separado nas configurações para chave própria do Google Cloud, usada na API oficial do Google Cloud Translation, salva só no aparelho. O Gemini segue como caminho principal e completo. O Google entra como reserva quando o Gemini falha por modelo, limite, instabilidade ou resposta inválida, e quando não há chave do Gemini mas há chave do Google. Português para armênio usa `pt` para `hy` no Google, e armênio para português usa `hy` para `pt`. Resultado só do Google mostra tradução base marcada como ajuda, sem inventar variante ocidental, pronúncia, transliteração, alternativa ou notas culturais. Camada gratuita oficial de 500 mil caracteres por mês conferida em 12/12/2026. Nenhuma rota gratuita não oficial é usada.
