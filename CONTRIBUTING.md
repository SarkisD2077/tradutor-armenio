# Como contribuir

Obrigado por querer ajudar! ❤️ Este projeto depende de quem conhece a língua armênia, sobretudo o **armênio ocidental**. Você **não precisa saber programar**.

## Se você não programa

Você só precisa de uma conta gratuita no GitHub (https://github.com/signup).

1. Vá na aba **Issues** do repositório e clique em **New issue**.
2. Escolha um formulário:
   - **Correção de tradução:** o app traduziu algo errado ou pouco natural.
   - **Revisar ou sugerir frase:** confirme uma frase da lista de referência (`dados/frases/`) ou sugira uma nova.
   - **Problema no app:** algo não funciona.
   - **Ideia:** uma sugestão para o projeto.
3. Preencha do seu jeito, em português, armênio ou os dois. Não se preocupe com formato.

Nunca cole chave de API, senha, documento de família ou dado pessoal numa issue pública. Para documentos antigos, aguarde o canal de teste com autorização e revisão de privacidade.

Depois, um mantenedor responde. Às vezes quem responde é o **IAN**, o agente de IA do projeto ([saiba mais](docs/ian.md)). Ele organiza sua sugestão, mas quem aprova é sempre uma pessoa.

### O que mais ajuda agora

- **Revisar as frases pendentes** em `dados/frases/ocidental.json` e `dados/frases/oriental.json`.
- **Sugerir frases do dia a dia** que você ouvia em casa: cumprimentos, carinhos, expressões da avó.
- **Dizer como se fala na sua família.** O ocidental varia de cidade para cidade e de família para família; essa diversidade é valiosa.

Quem revisar uma frase pode aparecer com o nome no campo `revisado_por`.

## Se você programa

1. Faça um fork e crie uma branch.
2. Edite `src/index.template.html` ou `prompts/system_prompt.xml` (nunca o `index.html` direto) e rode:
   ```
   python3 build.py
   python3 -m unittest
   python3 validar_dados.py
   ```
3. Faça commit do `index.html` gerado junto com suas mudanças e abra um pull request. A verificação automática roda as mesmas checagens.
4. **Nunca coloque chaves de API no código.**

Veja o [roteiro](docs/roadmap.md) para saber o que está planejado.

## Sobre o IAN

Só quem tem permissão de escrita no repositório pode acionar o IAN (escrevendo `/ian`). Isso evita abuso e gastos. Se você quer a ajuda dele, é só abrir sua issue; um mantenedor chama o IAN quando fizer sentido.

## Convivência

Seja gentil. Muita gente aqui está reaprendendo a língua da família, e todo mundo erra. Correções são bem-vindas; deboche não.

## Licença

O projeto é código aberto sob a licença MIT. Veja [LICENSE](LICENSE). Ao contribuir, você concorda que sua contribuição seja distribuída sob a mesma licença e declara que tem direito de enviar aquele conteúdo.

As skills guardadas em `.claude/skills/` mantêm a licença e a atribuição próprias naquela pasta.
