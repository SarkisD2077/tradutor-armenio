# Vitrine pública e agente IAN — plano de implementação

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Preparar o repositório para ficar público: textos que vendem a ideia, contribuição fácil para quem não programa, dados de frases validados e o agente IAN.

**Architecture:** Só arquivos estáticos e automações do GitHub. Um validador em Python (biblioteca padrão) garante o formato de `dados/frases/`. Um workflow de CI roda build, testes e validação. O IAN é o Claude Code Action com gatilho `/ian`, com regras em `CLAUDE.md` + `docs/ian.md`.

**Tech Stack:** Python 3 (stdlib, `unittest`), GitHub Actions, GitHub issue forms (YAML), `anthropics/claude-code-action@v1`.

**Spec:** `docs/superpowers/specs/2026-11-29-vitrine-e-ian-design.md`

## Global Constraints
- Todo texto voltado ao usuário em português do Brasil.
- Nenhuma chave de API no repositório; o IAN lê `ANTHROPIC_API_KEY` ou `CLAUDE_CODE_OAUTH_TOKEN` dos secrets.
- Gatilho do agente: `/ian` (nunca `@ian`).
- Toda frase nova entra com `"status": "pendente"`; só um revisor humano muda para `"revisada"`.
- `index.html` sempre igual ao gerado por `python3 build.py`.

## Review Focus
- Frase com `status: "revisada"` sem `revisado_por` → o validador deve recusar.
- `id` repetido entre arquivos de frases → recusar.
- Arquivo de frases com variante diferente da do nome do arquivo → recusar.
- JSON inválido em `dados/frases/` → erro legível com o nome do arquivo, não traceback.
- `/ian` escrito por quem não tem permissão de escrita → o action não roda (comportamento padrão do action; documentado no `CONTRIBUTING.md`).

---

### Task 1: Formato e validador de frases

**Files:** Create `dados/frases/oriental.json`, `dados/frases/ocidental.json`, `dados/frases/README.md`, `validar_dados.py`, `tests/test_validar_dados.py`

**Interfaces:** Produces `validar_arquivo(caminho: pathlib.Path, variante: str) -> list[str]` (lista de erros), `validar_pasta(pasta: pathlib.Path) -> list[str]`; CLI `python3 validar_dados.py` sai com 0 se ok, 1 se houver erros.

Campos de cada frase: `id` (`or-NNNN` / `oc-NNNN`), `pt`, `hy`, `transliteracao`, `guia_pronuncia_br`, `registro` (`informal|formal`), `status` (`pendente|revisada`), `revisado_por` (string ou null), `notas` (lista de strings).

- [ ] Testes: arquivo válido → `[]`; revisada sem revisor → erro; id duplicado → erro; prefixo errado (`or-` em ocidental) → erro; registro inválido → erro; JSON quebrado → erro com nome do arquivo.
- [ ] Rodar `python3 -m unittest -v` → FAIL. Implementar. Rodar → PASS. Semear com os dois exemplos do prompt (pendentes). `python3 validar_dados.py` → OK. Commit.

### Task 2: Correções no prompt + CI
**Files:** Modify `prompts/system_prompt.xml`, `index.html` (gerado); Create `.github/workflows/verificar.yml`
- [ ] Exemplo oriental e modelo do formato com tônica em maiúsculas. `python3 build.py`.
- [ ] Workflow em push/PR: `python3 build.py && git diff --exit-code index.html`, `python3 -m unittest`, `python3 validar_dados.py`. Rodar os três localmente → OK. Commit.

### Task 3: Formulários de issue
**Files:** `.github/ISSUE_TEMPLATE/{correcao-traducao,frase,problema,ideia}.yml`, `config.yml`
- [ ] Verificar que cada YAML carrega e tem `name`, `description`, `body`. Commit.

### Task 4: IAN
**Files:** `docs/ian.md`, `CLAUDE.md`, `.github/workflows/ian.yml`
- [ ] `ian.yml`: eventos `issues: opened`, `issue_comment: created`; `if` contém `/ian`; `trigger_phrase: "/ian"`; permissões mínimas; secrets. YAML carrega. Commit.

### Task 5: Textos da vitrine
**Files:** `README.md`, `docs/roadmap.md`, `CONTRIBUTING.md`
- [ ] Escrever; conferir links internos existem. Commit. Push para a branch.
