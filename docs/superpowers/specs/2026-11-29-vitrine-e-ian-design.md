# Design: vitrine pública e agente IAN

Data: 2026-11-29. Aprovado pelo usuário na conversa.

## Intenção
Deixar o repositório organizado e convincente antes de torná-lo público, para (a) atrair apoio (GitHub Sponsors, fundações, comunidade) e (b) receber ajuda, principalmente de falantes nativos que não programam. A visão de longo prazo inclui a leitura de documentos antigos de famílias da diáspora.

## Metas
- README que explica o problema, o que o app faz, para onde vai e como ajudar.
- Contribuir sem programar deve ser fácil: formulários de issue em português e um formato simples de frases revisadas.
- IAN, agente de IA do projeto, que atende contribuidores no repositório.

## Fora do escopo (vai para o roteiro)
Servidor/API route, TTS em nuvem, validação de JSON no app, protótipo de documentos antigos, IAN dentro do app, histórico/PWA.

## Anti-metas
- Apresentar tradução de IA como revisada.
- IAN aprovar, mesclar ou publicar algo sozinho.
- Notificar um usuário real do GitHub com o comando do agente (por isso `/ian`, não `@ian`).
- Versionar qualquer chave de API.

## Abordagens consideradas
1. **Só a vitrine (escolhida)**: docs, guia, formulários, formato de dados e correções pequenas. Rápido, e o pesado fica para quem chegar.
2. Vitrine + melhorias técnicas (servidor, validação, testes): mais sólido, atrasa o lançamento e gera custo antes de haver apoio.
3. Tudo + protótipo de documentos: muito maior e com viabilidade não testada.

## Entregas
1. `README.md` reescrito (problema, o que faz, IAN, roteiro resumido, como ajudar, Sponsors, aviso de IA).
2. `docs/roadmap.md` em fases: 1 tradutor + melhorias; 2 servidor, áudio, validação; 3 documentos antigos (começa por teste de viabilidade); 4 histórico, PWA, IAN no app.
3. `CONTRIBUTING.md`: primeiro quem não programa, depois quem programa.
4. Formulários em `.github/ISSUE_TEMPLATE/`: correção de tradução, revisar/sugerir frase, problema no app, ideia.
5. `dados/frases/` com formato documentado; começa com os dois exemplos do prompt, status `pendente`.
6. Correções: sílaba tônica em maiúsculas no exemplo oriental; workflow que falha se `index.html` difere do gerado por `build.py`.
7. IAN: `docs/ian.md` (personalidade e regras) e workflow com Claude Code Action, gatilho `/ian`, só em issues/comentários; usa secret `ANTHROPIC_API_KEY` ou `CLAUDE_CODE_OAUTH_TOKEN` configurado pelo dono.

## Decisões do construtor
Nomes exatos de arquivos e textos; tudo fica na branch até o usuário revisar, depois vai para a `main`.
