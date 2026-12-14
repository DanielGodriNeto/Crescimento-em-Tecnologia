# projeto-graph · Crescimento-em-Tecnologia

> **Leia este arquivo primeiro** em qualquer chat novo, junto com `git status` e `git log -n 5`.

## 1. Propósito
Plano de estudos E1 (cursos gratuitos com certificado verificável), catálogo de gaps de mercado, roteiros de releases (`Projeto 01`+) e automação de publicação no LinkedIn.

## 2. Regras Fixas de Execução
- **1 certificado = 1 release (`git tag`) = 1 post no LinkedIn** (nunca juntar dois certificados no mesmo post).
- **Ordem oficial:** seguir a fila E1 priorizada por horas/impacto (`relatorio_gaps_prioridades.html`).
- **Fluxo por curso:** salvar progresso com a extensão e commitar durante o curso; ao concluir, implementar no projeto correspondente criando **1 nova release**, atualizar `anotacoes/projeto-01/HANDOFF-ESTADO-ATUAL.md` + `projeto-graph/INDEX.md` + `mapa-sistema`, e publicar no LinkedIn via API oficial.
- **Sincronização Git:** checar commits recentes nos repos antes de iniciar qualquer tarefa.

## 3. Mapa de Arquivos Principais
- `cursos/LISTA-CURSOS-E1.md` — lista completa ordenada (`0` a `40` + Faixa Pleno) com links diretos de todos os cursos.
- `relatorio_gaps_prioridades.html` — ranking de gaps e ordem completa dos cursos E1.
- `projetos/01-plano-releases.md` — mapeamento incremental curso → release (`v0.1` a `v2.0`) do Projeto 01 (`pulsehook-api`).
- `projetos/02-plano-releases.md` — mapeamento incremental curso → release (`v0.1` a `v2.0`) do Projeto 02 (Dashboard TS + QA E2E).
- `projetos/03-plano-releases.md` — mapeamento incremental curso → release (`v0.1` a `v2.0`) do Projeto 03 (RAG, Eval & MCP Studio).
- `projetos/04-plano-releases.md` — mapeamento incremental curso → release (`v0.1` a `v2.0`) do Projeto 04 (Pipeline de Dados, dbt, DuckDB, PySpark & BI).
- `projetos/05-plano-releases.md` — mapeamento incremental curso → release (`v0.1` a `v2.0`) do Projeto 05 (Lab Infra, K8s, IaC, Redes & Suporte).
- `anotacoes/projeto-01/HANDOFF-ESTADO-ATUAL.md` — estado detalhado de métricas, posts e credenciais.
- `posts/01-mockup-projeto-01-aws-rest-api.md` — Post 01 (publicado).
- `posts/02-mockup-projeto-01-v03-sql-postgres.md` — Post 02 (métricas `v0.3.0` preenchidas; falta link do certificado HackerRank SQL + carrossel PDF).
- `scripts/linkedin_post.py` — publicador oficial API REST LinkedIn v202610 (OAuth + imagem/PDF + 1º comentário).

## 4. Estado Atual (`2026-12-08`)
- **Concluídos:** AWS Cloud Essentials (`v0.1.0`), HackerRank REST API Intermediate (`3D53EE0041DD`, `v0.2.0`), implementação `v0.3.0` no `pulsehook-api`.
- **LinkedIn API:** autenticada (`urn:li:person:A4UOKfKhZ-`, token em `~/.linkedin_publisher.env` válido até `2027-02-06`).
- **Próximo passo:** concluir **HackerRank SQL (Basic / Interm. / Adv.)** → gerar carrossel PDF + publicar Post 02 → seguir para **TAU API Testing Path** (`v0.4.0`).

## 5. TODOs Fixos (Catalogação & Badges)
- [ ] **Mural de Badges retroativo (`~/Documents/Github/DanielGodriNeto/README.md`):** gerar badges Shields.io clicáveis + `assets/badge.svg` para **todos os cursos já concluídos** (AWS Cloud Practitioner Essentials, AI Fluency: Framework & Foundations, HackerRank REST API Intermediate, etc.) e completar a seção "Certifications & Badges" no README do perfil (HackerRank SQL Basic já adicionado).
- [x] **Catalogar `HackerRank-SQL-Basic` (`fd42fbe736e7`):** concluído em Modo B (Zero Leak + SQLite WASM/`sql.js` + `17/17` pytest + Benchmark 60k linhas até `76.8x` + sincronização completa), repositório público `DanielGodriNeto/HackerRank-SQL-Basic`.
- [x] **Catalogar `TAU-Introduction-to-Playwright` (`cdc03542`):** concluído em Modo A (8 notas + 26 questões oficiais + `lab/` Playwright TS strict `8/8` passing, `1.90x` speedup 4 workers + Big Tech Release UI + roteiro 30s LinkedIn), repositório público `DanielGodriNeto/TAU-Introduction-to-Playwright`.
- [ ] **Fila seguinte em `Downloads/inbox-cursos/`:**
  - `HackerRank-REST-API-Intermediate` (`3d53ee0041dd`) — Modo B (Zero Leak)
  - `TAU-Advanced-Playwright` (`5b3ae3ab`) — Modo A (com transcrições)
  - `Databricks-GenAI-Fundamentals` (`d4adbb5c-42c1-496a-992a-0aa36e491db3`) — Modo B (Zero Leak)
