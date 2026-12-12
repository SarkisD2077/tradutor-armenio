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
- Fonte e velocidade: Noto Sans Armenian pelo Google Fonts, pesos 400, 500, 600 e 700, licença OFL, nenhum arquivo de fonte no repositório. A pilha do corpo usa a fonte e os textos em armênio recebem destaque com marcação de idioma `hy`, incluindo tradução principal, alternativa e entrada na direção armênio para português. Nos modelos Gemini 3, `thinkingConfig.thinkingLevel` vai como `low` para reduzir espera em tradução curta, sem usar `minimal`. Se a API recusar esse campo, o app tenta uma vez sem ele antes de qualquer reserva. A temperatura segue em 0.3 porque a meta é baixa variação na tradução e no JSON, e o ganho de velocidade vem do raciocínio menor. Durante a espera, o botão mostra estado ocupado com `aria-busy` e indicador visual, sem bloquear o restante da tela.
