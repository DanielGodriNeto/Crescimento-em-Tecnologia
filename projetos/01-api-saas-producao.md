# Projeto 01 — API SaaS Multi-Container em Produção

> **Objetivo:** Cobrir de uma só vez os gaps centrais de Backend Python, Banco Relacional, Auth, Cloud, Observabilidade e CI/CD, provando na prática os certificados iniciais da trilha E1.  
> **Execução passo a passo (1 curso = 1 release no mesmo repo):** [`01-plano-releases.md`](01-plano-releases.md) (`v0.1` AWS → `v0.2` HackerRank REST API → `v0.3` SQL → ... → `v1.0` → `v2.0` Pleno).

## Base do Projeto
API REST assíncrona para gestão de tarefas/webhooks multi-usuário (incluindo webhook de pagamento Stripe em modo teste com validação HMAC) com filas em background, cache, rate limiting, métricas em tempo real, tracing e deploy seguro em nuvem (Free Tier) sem chaves estáticas.

## Cursos E1 que Alimentam este Projeto
- **Base concluída:** AWS Cloud Essentials – Knowledge Badge *(já feito)*
- **Provas & Certificados:** HackerRank REST API + SQL + Problem Solving + Python · TAU API Testing Path · Redis University (`Get Started with Redis`) · AWS Serverless Learning Plan · Linux Foundation `LFS148` (OpenTelemetry + GitOps) & `LFD121` (Secure Software) · Great Learning / SkillUp (Scalable System Design)

## Tecnologias & Stack
- **Backend:** Python 3.12, FastAPI, Pydantic v2, `asyncio` + `httpx`, `mypy` (strict), `cProfile` (relatório de profiling de endpoint)
- **Banco & Migrations:** PostgreSQL 16, SQLAlchemy 2.0 (async), Alembic
- **Auth, Segurança & Pagamentos:** JWT (access + refresh token), OAuth2 Password/Bearer, Argon2/bcrypt, webhook Stripe em modo teste (assinatura HMAC)
- **Cache & Filas:** Redis (cache + rate limiting por IP) + worker assíncrono (RQ ou Celery) + healthchecks (`/healthz`) e graceful shutdown com exponential backoff
- **Infra & Cloud:** Docker Compose (API + Postgres + Redis + Nginx HTTPS), deploy em AWS EC2/S3/Lambda ou Cloud Run com **OIDC no GitHub Actions** (zero chaves estáticas)
- **Observabilidade:** `structlog` (JSON logs com `request_id`), OpenTelemetry + Prometheus + Grafana no Compose, **Sentry** (error tracking Free Tier)
- **Qualidade & Shift-Left CI:** `pytest` (mocks/fixtures), `pytest-cov` (>=80%), Postman/Newman no GitHub Actions (`ruff` + `mypy` + **Trivy** container scan + build Docker)

## Metodologia & Entregáveis
1. **Arquitetura limpa:** regras de negócio puras no centro; banco, Redis, Stripe e auth em adaptadores.
2. **API versionada (`/api/v1`)** com paginação cursor/offset, OpenAPI/Swagger limpo e relatório de profiling (`cProfile`) de antes/depois.
3. **Shift-Left & Segurança no CI:** pipeline com OIDC para deploy, scan **Trivy** na imagem Docker e badges verdes no topo do README com diagrama Mermaid.

## Gaps Resolvidos (19 P0/P1 + 5 P2/2026)
- **P0:** `#1` AWS (EC2/S3/IAM), `#4` PostgreSQL 16, `#7` FastAPI + Pydantic, `#11` Docker Compose multi-container, `#12` JWT & OAuth2, `#13` Testes de Contrato/API, `#41` Cobertura (`pytest-cov`), `#92` Badges de CI
- **P1:** `#33` Prometheus & Grafana, `#36` Filas/Mensageria, `#44` GitHub Actions avançado, `#47` Python Async, `#53` Logging JSON (`structlog`), `#55` Serverless, `#56` Nginx/HTTPS, `#57` ORM (SQLAlchemy 2.0), `#59` Redis Cache/Rate Limit, `#61` Mocks/Fixtures, `#63` Migrations (Alembic), `#70` Design/Versionamento de APIs, `#72` `mypy` strict
- **P2 & Mercado 2026:** `#75` Webhooks Stripe HMAC, `#91` OpenTelemetry, `#93` Profiling (`cProfile`), `#101` Sentry, `#113` Healthchecks/Graceful Shutdown/Retries, **CI via OIDC sem chaves estáticas**, **Trivy container scan (Shift-Left)**

## Evolução v2 — Nível Pleno (Upgrade no Mesmo Repo)
> *Fazer somente após fechar a v1 acima — transforma o mesmo repositório em prova de engenharia Pleno e AppSec.*
- **Arquitetura & Eventos (EDA):** implementar **idempotência** nas filas/webhooks (tabela de chaves de deduplicação) + **Dead-Letter Queue (DLQ)** para mensagens envenenadas e **Circuit Breaker** nas chamadas externas.
- **Zero-Downtime Migrations:** aplicar e documentar 1 migração no Alembic seguindo o padrão **Expand-and-Contract** (retrocompatível sem derrubar requisições).
- **SLIs / SLOs & ADRs:** definir painel no Grafana com SLO de latência p95 e *Error Budget*, mais 3 registros em `docs/adr/` explicando trade-offs reais.
- **AppSec Pleno (Cibersegurança):** adicionar **Threat Modeling (STRIDE)** no `docs/SECURITY.md`, gerar **SBOM** da imagem no CI, rodar **SAST (`bandit`/`semgrep`)** e **DAST (`OWASP ZAP` baseline)** contra a API em staging.

---

## Instruções de Feedback & Retorno (Salvar neste folder)
Ao avançar ou concluir este projeto, registre suas anotações **aqui mesmo** (e, se gerar relatórios/prints extras, salve em `Crescimento-em-Tecnologia/anotacoes/projeto-01/`). Isso permite retomar a saga e atualizar seus currículos/portfólio com precisão depois.

- **Status:** `[ ] Não iniciado` | `[x] Em andamento` *(v0.1.0, v0.2.0 e v0.3.0 concluídas)* | `[ ] Concluído`
- **Link do repositório / deploy:** https://github.com/DanielGodriNeto/pulsehook-api (Releases: [`v0.1.0`](https://github.com/DanielGodriNeto/pulsehook-api/releases/tag/v0.1.0), [`v0.2.0`](https://github.com/DanielGodriNeto/pulsehook-api/releases/tag/v0.2.0), [`v0.3.0`](https://github.com/DanielGodriNeto/pulsehook-api/releases/tag/v0.3.0))
- **Métricas reais para o CV:**
  - **14 endpoints** REST versionados (`/healthz`, `/api/v1/tasks`, `/api/v1/webhooks`, `/api/v1/analytics/tasks`, `/api/v1/analytics/webhooks` com Swagger OAS 3.1)
  - **92.37%** de cobertura (`pytest-cov` contra **PostgreSQL 16 real**; **56/56** testes passando: 39 unit/integração + 3 analytics CTE + 14 property-based Schemathesis)
  - **0** erros no `mypy --strict` (`disallow_any_explicit = true`, 37 arquivos) e **0** issues no `ruff` (44 arquivos)
  - **14/14** requests e **23/23** assertions aprovadas no Postman/Newman sobre HTTPS (`https://localhost`, Postgres 16 + Nginx TLS 1.3) com **14ms** de latência média (min 7ms, max 46ms)
  - **`EXPLAIN (ANALYZE, BUFFERS)` em 50.000 tarefas (`docs/sql-explain.md`):** keyset cursor + `status` caiu de **`6.012 ms` (`Seq Scan`, `1,180` buffers) para `0.053 ms` (`Index Scan`, `5` buffers — 113.4x mais rápido)**; query de tag array caiu de **`9.158 ms` para `0.047 ms` (194.9x)**; CTE + Window Function agregou 50k linhas em **`11.036 ms`**
  - **0** chaves estáticas da AWS no GitHub (`AWS_ACCESS_KEY_ID`); deploy preparado via **OIDC + Terraform/CloudFormation**
- **Principais aprendizados / dificuldades:**
  - Na `v0.2.0`, o **Schemathesis v4** expôs 4 bugs de contrato (`Allow` header 405, `due_at` numérico `0`, `maxLength` de tags e `400` OpenAPI). Na `v0.3.0` contra PostgreSQL 16 real, pegou **colisão `/stats` vs `/{task_id}`** (resolvida movendo para `/api/v1/analytics/*`), `StringDataRightTruncationError` em URL > 512 chars e `\u0085`/`\x00` no Postgres.
  - `pytest-asyncio` cria um novo event loop por teste, exigindo `NullPool` em `environment="test"` para evitar erros cross-loop do `asyncpg`, mantendo `pool_size=5` em produção.
- **Decisões técnicas e trade-offs:**
  - A troca de memória (`v0.2.0`) para **PostgreSQL 16 + SQLAlchemy 2.0 async + Alembic (`v0.3.0`)** ocorreu atrás dos `Protocol` ports sem quebrar nenhum contrato de rota existente.
  - Paginação por cursor executada direto no SQL (`(created_at, id) < ($1, $2)` com índice composto descendente), evitando degradação de `OFFSET`.
  - Endpoints analíticos em `/api/v1/analytics/*` com CTEs (`status_counts`, `priority_counts`, `UNNEST(events)`) e Window Functions (`SUM() OVER ()`, `RANK() OVER`, `DENSE_RANK() OVER`).
- **Próximo passo ao retomar:**
  - Concluir o curso **TAU API Testing Path** e implementar a **`v0.4.0`** (JWT access + refresh token, OAuth2 Bearer, Argon2, isolamento multi-usuário e webhook Stripe modo teste com assinatura HMAC). Ver relatórios detalhados em [`anotacoes/projeto-01/v0.1-v0.2-relatorio.md`](../anotacoes/projeto-01/v0.1-v0.2-relatorio.md) e [`anotacoes/projeto-01/v0.3-relatorio.md`](../anotacoes/projeto-01/v0.3-relatorio.md). 
