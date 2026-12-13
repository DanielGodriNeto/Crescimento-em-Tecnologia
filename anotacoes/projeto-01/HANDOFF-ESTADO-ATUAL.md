# Handoff — Estado Atual (Projeto 01, Trilha E1, LinkedIn e Portfólio)

> Última atualização: `2026-12-08` · Mantém o contexto enxuto para continuar em chat novo sem re-explorar o histórico.

---

## 0. Regras Fixas de Execução (Não Quebrar)
- **1 certificado = 1 release (`git tag`) = 1 post no LinkedIn:** nunca juntar dois certificados no mesmo post.
- **Ordem oficial:** seguir a lista E1 priorizada por horas/impacto (`relatorio_gaps_prioridades.html`).
- **Fluxo por curso:** durante o curso, salvar progresso com a extensão e commitar; ao concluir, implementar no projeto correspondente o que foi aprendido criando **1 nova release (`git tag`)**, atualizar este handoff e publicar o post no LinkedIn via API oficial.
- **Sincronização via GitHub:** antes de agir em qualquer chat novo, sempre verificar `git status` e `git log -n 5` (ou commits no GitHub) nos repositórios do projeto para pegar o que o usuário já commitou.

---

## 1. Projeto 01 (`pulsehook-api`)
- **Repositório público:** https://github.com/DanielGodriNeto/pulsehook-api
- **Local:** `~/Documents/Github/pulsehook-api` (`.codegraph` ativo)
- **Plano incremental (1 curso E1 = 1 release):** `~/Documents/Github/Crescimento-em-Tecnologia/projetos/01-plano-releases.md`
- **Releases concluídas:**
  - `v0.1.0` — **AWS Cloud Essentials – Knowledge Badge** (concluído): `/healthz` FastAPI + Python 3.12 + `uv`, Dockerfile non-root (`UID 10001`), Nginx 1.27 TLS 1.3/HSTS, Terraform & CloudFormation Free Tier, GitHub Actions + OIDC sem chaves estáticas.
  - `v0.2.0` — **HackerRank REST API (Intermediate)** (`ID: 3D53EE0041DD`, `https://www.hackerrank.com/certificates/3d53ee0041dd`, 07 Dez 2026): arquitetura limpa com `Protocol` ports (`src/pulsehook/domain/ports.py`), 12 rotas OAS 3.1, Pydantic v2 (`extra="forbid"`), paginação dual (cursor Base64url `(created_at, UUID)` + offset), erros RFC 9457.
  - `v0.3.0` — **PostgreSQL 16 + SQLAlchemy 2.0 Async + Alembic** (tagueada em `pulsehook-api`, aguardando conclusão do certificado **HackerRank SQL** para publicar o Post 02): adapters async sem quebrar contratos `/api/v1`, endpoints `/api/v1/analytics/*` com CTEs + Window Functions, benchmark 50k linhas (`docs/sql-explain.md`).
- **Métricas reais medidas (`v0.3.0` — CI 100% verde):**
  - Cobertura `pytest --cov=pulsehook` vs PG16: `92.37%` (meta `>= 80%`)
  - Testes: `56/56` passando contra Postgres 16 real (`pytest` + `schemathesis` v4)
  - Benchmark `EXPLAIN (ANALYZE, BUFFERS)` 50k linhas: keyset cursor + `status` caiu de `6.012 ms` (`1,180` buffers) para `0.053 ms` (`5` buffers) — **`113.4x` mais rápido**
  - `mypy --strict` (37 arquivos) + `ruff` (44 arquivos): `0` erros / `0` issues
  - Newman E2E sobre HTTPS (PG16 + Nginx TLS 1.3): `14/14` requests, `23/23` assertions, latência média `14ms`

## 2. Trilha E1 de Cursos (Pós-limpeza de cursos descontinuados)
- Catálogo atualizado em `~/Documents/Github/Crescimento-em-Tecnologia/relatorio_gaps_prioridades.html` (`121` gaps: `111` cobertos por cursos).
- **40 cursos ativos 100% gratuitos com certificado verificável:** alcançam `80%` (`89/111`) em `289h` (`26` cursos) e `100%` dos cursos gratuitos (`97/111 = 89.8%`) em `652h`.
- **Removidos/atualizados:** Postman Student Expert (aposentado 2026-03-23) substituído por HackerRank REST API + TAU API Testing; Snyk Learn (encerra 2027-01-15) substituído por `LFD121`; Redis `RU101` renomeado para *Get Started with Redis*.
- **Próximo curso da fila (`v0.3.0`):** **HackerRank SQL (Basic / Intermediate / Advanced)**.

## 3. LinkedIn & Publicador Oficial (0 Tokens de IA)
- **Post 01 (`v0.1.0` + `v0.2.0`) — PUBLICADO:**
  - Arquivo: `~/Documents/Github/Crescimento-em-Tecnologia/posts/01-mockup-projeto-01-aws-rest-api.md`
  - Permalink: https://www.linkedin.com/feed/update/urn:li:activity:7536119276102131714/ (`https://lnkd.in/p/dJBWCzvx`)
  - Mídia anexada: `swagger-ui-v0.2.0.png`, `aws-cloud-practitioner-certificate.png`, print do certificado HackerRank REST API.
  - 1º comentário enviado com links do repo, release `v0.2.0` e certificado HackerRank.
- **Post 02 (`v0.3.0`: PostgreSQL 16 + SQLAlchemy 2.0 + Alembic + HackerRank SQL) — QUASE PRONTO:**
  - Mockup já preenchido com métricas reais da `v0.3.0` em `~/Documents/Github/Crescimento-em-Tecnologia/posts/02-mockup-projeto-01-v03-sql-postgres.md`.
  - **Pendente para publicar:** link do certificado **HackerRank SQL** (`[LINK_CERTIFICADO_HACKERRANK_SQL]`) + gerar o carrossel PDF de 6 slides.
- **Script oficial de publicação (API REST LinkedIn v202610, 0 tokens):**
  - Script: `~/Documents/Github/Crescimento-em-Tecnologia/scripts/linkedin_post.py` (corrigido para `utf-8-sig` no `.env` e para ignorar hits sem `code`/`error` no callback).
  - App criado no LinkedIn Developers: `Daniel Portfolio Publisher` (produtos ativos: *Share on LinkedIn* `w_member_social` + *Sign In with LinkedIn using OpenID Connect*; redirect `http://localhost:8765/callback`; logo em `posts/linkedin-app-logo.png`).
  - **Autenticação OAuth CONCLUÍDA:** `URN=urn:li:person:A4UOKfKhZ-`, token salvo em `~/.linkedin_publisher.env` (expira em `2027-02-06`).
  - Nota operacional: o navegador embutido do IDE bloqueia redirect HTTPS → `http://localhost:8765/callback` (`net::ERR_ABORTED`); se precisar reautenticar no futuro, abrir a URL de autorização direto no navegador externo do Windows.
  - Atenção ao testar o 1º comentário via API: caso `POST /rest/socialActions/{urn}/comments` retorne `403` (restrição de *Community Management API*), o script não falha o post — ele exibe o permalink e o texto do comentário para colar na hora.

## 4. Portfólio, Mapa Central e Regra Global
- **Portfólio:** `~/Documents/Github/Resume-Portifolio-Vagas` (`index.html` e `README.md`) atualizado com `PulseHook API` como Projeto `01/11` e credenciais AWS + HackerRank. Testes JS (`node tests/jokenpo-logic.test.js`) e parse HTML passaram.
- **Mapa Central ativo:** `~/Documents/Github/mapa-sistema` (nota `projetos/pulsehook-api.md` criada com `categoria: ferramentas`, `estado: ativo`, sincronizada com `mapa-sistema-public` via `python -I scripts/mapa_sync.py --public ../mapa-sistema-public` -> `135 projetos, 141 skills`).
- **Regra Global:** `~/.gemini/config/rules/GEMINI.md` atualizado na seção `Git & Projeto Novo` para tornar padrão atualizar `Resume-Portifolio-Vagas`, `mapa-sistema` + `mapa_sync.py --public ../mapa-sistema-public`, e `codegraph` após todo projeto novo ou release relevante.
- **Pendente de Git (revisar e commitar quando quiser):** mudanças locais em `Crescimento-em-Tecnologia`, `Resume-Portifolio-Vagas`, `mapa-sistema` e `mapa-sistema-public`.
