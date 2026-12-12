# Design: Tradutor Armênio (protótipo)

Data: 2026-11-29. Aprovado pelo usuário na conversa.

## Intenção
Brasileiros digitam uma frase e recebem tradução natural PT-BR ↔ armênio, com transliteração, guia de pronúncia, alternativa de registro e notas culturais.

## Metas
- Protótipo testável no celular, usando o prompt de sistema do usuário sem alterações.
- Resultado em cards legíveis; botão de áudio quando houver voz hy-AM.

## Fora do escopo (por ora)
Histórico, login, tradução nova offline completa, servidor, TTS em nuvem.

## Anti-metas
Expor chave de API em código publicado; apresentar tradução de IA como revisada.

## Abordagens consideradas
1. **Página estática com chave do usuário (escolhida):** mais rápida, sem backend; chave só no aparelho.
2. Next.js + API route no Vercel: chave protegida, mais trabalho. Fica como próximo passo.
3. PWA instalável: manifesto e service worker simples preparam o caminho, sem prometer tradução nova offline.

## Decisões
- Motor: Gemini (`gemini-3.8-flash` por padrão, configurável), `responseMimeType: application/json`. Modelos salvos aposentados conhecidos (`gemini-2.5-flash` e `gemini-3.1-flash`) são corrigidos para o padrão antes da chamada, preservando a chave do usuário. Se um modelo responder como não encontrado, a recuperação tenta uma vez o padrão e depois uma vez `gemini-3.5-flash-lite`, salvando o modelo que funcionar, sem repetir tentativas.
- Entrada: JSON `{texto, direcao, variante, tom?}`; `tom` omitido quando "automático".
- Prompt versionado em `prompts/` e embutido por `build.py`.
- Áudio: `speechSynthesis` com voz `hy*`; mensagem clara quando ausente.
- Ajuda opcional do Google Tradutor: campo separado nas configurações para chave própria do Google Cloud, usada na API oficial do Google Cloud Translation, salva só no aparelho. O Gemini segue como caminho principal e completo. O Google entra como reserva quando o Gemini falha por modelo, limite, instabilidade ou resposta inválida, e quando não há chave do Gemini mas há chave do Google. Português para armênio usa `pt` para `hy` no Google, e armênio para português usa `hy` para `pt`. Resultado só do Google mostra tradução base marcada como ajuda, sem inventar variante ocidental, pronúncia, transliteração, alternativa ou notas culturais. Camada gratuita oficial de 500 mil caracteres por mês conferida em 12/12/2026. Nenhuma rota gratuita não oficial é usada.
- Fonte e velocidade: Noto Sans Armenian variável instalada no projeto em `assets/fonts/NotoSansArmenian.ttf`, baixada da fonte oficial do repositório Google Fonts, com licença OFL e atribuição em `assets/fonts/`. A interface carrega a fonte por `@font-face` local com `font-display: swap`, faixa de pesos de 100 a 900 e pilha de reserva do sistema. Os textos em armênio recebem destaque com marcação de idioma `hy`, incluindo tradução principal, alternativa e entrada na direção armênio para português. Nos modelos Gemini 3, `thinkingConfig.thinkingLevel` vai como `low` para reduzir espera em tradução curta, sem usar `minimal`. Se a API recusar esse campo, o app tenta uma vez sem ele antes de qualquer reserva. A temperatura segue em 0.3 porque a meta é baixa variação na tradução e no JSON, e o ganho de velocidade vem do raciocínio menor. Durante a espera, o botão mostra estado ocupado com `aria-busy` e indicador visual, sem bloquear o restante da tela.
- Busca local rápida: `build.py` embute as frases de `dados/frases/oriental.json` e `dados/frases/ocidental.json`, com variante, no `index.html`. A busca é determinística no aparelho, sem embeddings em nuvem e sem custo, com normalização sem acentos e pontuação, tokens e pontuação no estilo BM25 nos dois sentidos, respeitando variante e dando peso ao registro quando o tom é informado. Acerto exato ou quase exato só responde sem API quando a frase tem status revisada. Frase pendente nunca é resposta direta autoritativa. Para frase nova, até 3 referências próximas seguem no payload ao Gemini como contexto curto, com status de revisão, e o prompt manda tratar pendente só como exemplo não revisado.
- Cache local: traduções concluídas ficam no aparelho em lista limitada a 100 itens, com chave por direção, variante, tom e texto normalizado. Acerto de cache responde sem API e sem rede. Configurações têm botão para apagar cache local, e apagar chaves também apaga o cache.
- Caminho offline: `manifest.webmanifest` e `sw.js` guardam app, fonte local, licença e ícone depois da primeira visita em endereço seguro. O índice de frases vai embutido no app, então entra junto. O cache do service worker tem versão clara, navegação busca rede primeiro e cai para o app guardado sem rede, arquivos locais usam cache com atualização em segundo plano e caches antigos do projeto são removidos na ativação. APIs externas nunca entram nesse cache. Sem rede, frase revisada e repetição em cache respondem. Tradução nova offline continua fora do escopo.
- Fonte do resultado: a interface mostra origem discreta do resultado, frase revisada, cache local, Gemini ou ajuda do Google, sem poluir a tela.
- Privacidade: busca e cache ficam no aparelho. Texto novo só sai quando a pessoa usa API oficial configurada por ela. Nenhuma chave entra no repositório.
