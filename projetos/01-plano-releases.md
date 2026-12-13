# Projeto 01 — Plano Incremental por Versão (1 Curso = 1 Release)

> **Regra do jogo:** Você **não** espera terminar todos os cursos para codar, e **não** cria um repositório novo por curso. Cada curso concluído destrava uma nova release (`git tag`) no **mesmo repositório** da API SaaS (`Projeto 01`), com PR próprio, métricas novas e matéria-prima para post no LinkedIn seguindo [`posts/INSTRUCOES-POSTS-LINKEDIN.md`](../posts/INSTRUCOES-POSTS-LINKEDIN.md).

| Release | Curso / Certificado vinculado | Status do curso | Foco da entrega no código |
| :-: | :--- | :-: | :--- |
| **`v0.1`** | **AWS Cloud Essentials – Knowledge Badge** | ✅ **Concluído** | Infra AWS (S3/EC2/IAM), Docker, Nginx HTTPS, `/healthz`, OIDC no CI |
| **`v0.2`** | **HackerRank REST API (Intermediate)** (`3D53EE0041DD`) | ✅ **Concluído** | FastAPI + Pydantic v2 (`/api/v1`), paginação, `mypy` strict, `pytest-cov` (>=80%) |
| **`v0.3`** | **HackerRank SQL (Basic / Interm. / Adv.)** | ⏳ Próximo (5h) | PostgreSQL 16 no Compose, SQLAlchemy 2.0 async, Alembic, `EXPLAIN ANALYZE` |
| **`v0.4`** | **TAU API Testing Path** | ⏳ Fila E1 (4h) | JWT (access + refresh) + OAuth2 + Argon2, testes de permissão e Stripe HMAC |
| **`v0.5`** | **System Design (GL/SkillUp) + HackerRank Problem Solving/Python** | ⏳ Fila E1 (11h) | `asyncio` + `httpx`, retries/exponential backoff, graceful shutdown, `cProfile` |
| **`v0.6`** | **Redis University: Get Started with Redis + Python** | ⏳ Fila E1 (10h) | Cache Redis, rate limiting por IP, worker assíncrono (RQ/Celery) |
| **`v0.7`** | **AWS Serverless Learning Plan + Badge** | ⏳ Fila E1 (16h) | Função AWS Lambda em Python acionada por evento/fila integrada à API |
| **`v1.0`** | **Linux Foundation `LFS148` (OpenTelemetry + GitOps)** | ⏳ Fila E1 (18h) | `structlog` JSON, OpenTelemetry, Prometheus + Grafana, Sentry e Trivy scan no CI |
| **`v2.0`** | **Linux Foundation `LFD121` (Developing Secure Software)** | ⏳ Pleno (16h) | Idempotência + DLQ, Circuit Breaker, Expand-Contract, SLIs/SLOs, STRIDE, SBOM, SAST/DAST |

---

## `v0.1` — Fundação Cloud & Deploy Seguro *(Curso: AWS Cloud Essentials — ✅ Já feito)*

**Objetivo:** Colocar o esqueleto da API de pé na AWS sem chaves estáticas no GitHub.
- **O que construir:**
  - App mínimo (apenas `/healthz` retornando status + versão) em `Dockerfile` enxuto + `docker-compose.yml` com Nginx como proxy reverso (HTTPS/TLS).
  - Bucket S3 + role IAM no Free Tier da AWS.
  - Pipeline no GitHub Actions autenticando na AWS via **OIDC** (sem `AWS_ACCESS_KEY_ID` fixa) e rodando `ruff`.
  - `README.md` inicial com diagrama Mermaid da infra e instruções `docker compose up`.
- **Critério de pronto:** `git tag v0.1.0` publicada, `/healthz` respondendo em HTTPS e deploy automático via OIDC verde.

---

## `v0.2` — Contrato REST, Tipagem & Testes *(Curso: HackerRank REST API Intermediate — ✅ Já feito)*

> *Nota:* Como você já tem **AWS** e **HackerRank REST API** prontos hoje, dá para entregar `v0.1` e `v0.2` em sequência rápida e já publicar o **Post 01 no LinkedIn** ([`01-mockup-projeto-01-aws-rest-api.md`](../posts/01-mockup-projeto-01-aws-rest-api.md)).

**Objetivo:** Transformar o esqueleto em uma API REST limpa, versionada e testada.
- **O que adicionar sobre a `v0.1`:**
  - Endpoints versionados (`/api/v1/tasks` e `/api/v1/webhooks`) com **FastAPI + Pydantic v2** e OpenAPI/Swagger documentado.
  - Paginação **cursor e offset** padronizada + códigos HTTP corretos e tratamento uniforme de erros.
  - Tipagem estrita com **`mypy` (strict)** e suíte **`pytest` + `pytest-cov` (>=80%)** usando mocks/fixtures no GitHub Actions.
  - Testes automatizados de contrato de API (OpenAPI / `httpx` / Postman-Newman no CI).
- **Critério de pronto:** `git tag v0.2.0`, cobertura >=80% no badge do README e Swagger navegável.
- **Post LinkedIn #1:** Carrossel 6 slides unindo `v0.1` + `v0.2` + **AWS Cloud Essentials** + **HackerRank REST API**.

---

## `v0.3` — Persistência Real, Migrations & Performance SQL *(Curso: HackerRank SQL — 5h)*

**Objetivo:** Trocar dados em memória por banco relacional de produção com schema versionado.
- **O que adicionar sobre a `v0.2`:**
  - Serviço **PostgreSQL 16** no `docker-compose.yml` com volume persistente e healthcheck.
  - Camada de repositório isolada com **SQLAlchemy 2.0 (async)** + **Alembic** versionando todas as tabelas e índices.
  - 2 endpoints analíticos/agregados usando CTEs/Window Functions + documento `docs/sql-explain.md` com `EXPLAIN ANALYZE` antes/depois de criar índice.
- **Critério de pronto:** `git tag v0.3.0`, migrations rodando limpo do zero no CI e `EXPLAIN ANALYZE` registrado.

---

## `v0.4` — Autenticação, Permissões & Webhooks Assinados *(Curso: TAU API Testing Path — 4h)*

**Objetivo:** Proteger a API com auth real e validar assinatura HMAC em webhooks.
- **O que adicionar sobre a `v0.3`:**
  - Login **JWT (access + refresh token) + OAuth2 Bearer** com hash Argon2/bcrypt e isolamento multi-usuário.
  - Endpoint de webhook **Stripe (modo teste)** validando assinatura **HMAC** no header.
  - Suíte negativa de testes no CI: acesso sem token, token expirado, usuário A tentando ler recurso do usuário B (403) e assinatura HMAC inválida.
- **Critério de pronto:** `git tag v0.4.0` com 100% dos fluxos de permissão e webhook cobertos por testes automatizados.

---

## `v0.5` — Concorrência Python, Resiliência & Profiling *(Cursos: System Design 5h + HackerRank Problem Solving/Python 6h)*

**Objetivo:** Deixar o código rápido, assíncrono e resiliente a falhas externas.
- **O que adicionar sobre a `v0.4`:**
  - Chamadas externas assíncronas com **`asyncio` + `httpx`** usando timeout explícito e **exponential backoff** em retries.
  - **Graceful shutdown** da aplicação + `/healthz` verificando conexão real com Postgres.
  - Relatório de profiling com **`cProfile`** (antes vs. depois) identificando e resolvendo 1 gargalo real de CPU ou query.
- **Critério de pronto:** `git tag v0.5.0` com relatório de `cProfile` salvo em `docs/profiling.md`.

---

## `v0.6` — Cache, Rate Limiting & Filas em Background *(Curso: Redis University Get Started — 10h)*

**Objetivo:** Tirar trabalho pesado do request HTTP e proteger a API contra abuso.
- **O que adicionar sobre a `v0.5`:**
  - Serviço **Redis** no `docker-compose.yml`.
  - **Cache** nos endpoints de leitura + **Rate Limiting por IP/usuário** retornando `429 Too Many Requests`.
  - **Worker assíncrono (RQ ou Celery)** processando envio/disparo de webhooks fora da requisição HTTP.
- **Critério de pronto:** `git tag v0.6.0` com medição de **latência p95 antes vs. depois do cache**.
- **Post LinkedIn #2 (opcional):** *"Como adicionei cache Redis + worker assíncrono na API e derrubei a latência p95 de Xms para Yms"* (citando Redis University + System Design).

---

## `v0.7` — Extensão Serverless *(Curso: AWS Serverless Learning Plan — 16h)*

**Objetivo:** Provar integração híbrida entre container e computação serverless na AWS.
- **O que adicionar sobre a `v0.6`:**
  - 1 função **AWS Lambda** em Python (ex.: processador de eventos/notificações ou geração de relatório no S3) acionada via API Gateway ou fila.
  - Testes unitários locais com `pytest` simulando o payload do evento AWS.
- **Critério de pronto:** `git tag v0.7.0` com função Lambda testada no CI e documentada no diagrama Mermaid.

---

## `v1.0` — Observabilidade Completa & Shift-Left CI *(Curso: Linux Foundation LFS148 OpenTelemetry — 18h)*

> **Marco importante:** Fecha integralmente a **v1 (nível Estágio/Júnior)** do [`01-api-saas-producao.md`](01-api-saas-producao.md).

**Objetivo:** Enxergar tudo que acontece em produção e blindar a imagem Docker antes do deploy.
- **O que adicionar sobre a `v0.7`:**
  - Logs estruturados em JSON (**`structlog`** com `request_id` / `correlation_id`).
  - Tracing distribuído com **OpenTelemetry** (API + worker) + métricas no **Prometheus + painel Grafana** no Compose.
  - **Sentry** (Free Tier) para rastreamento de exceções + **Trivy** escaneando a imagem Docker no GitHub Actions.
- **Critério de pronto:** `git tag v1.0.0`, painel Grafana printado no README e 0 vulnerabilidades críticas/altas no Trivy.
- **Post LinkedIn #3:** Release `v1.0.0` completa com vídeo/prints do Grafana + traces OpenTelemetry + Trivy verde.

---

## `v2.0` — Upgrade Nível Pleno & AppSec *(Curso: Linux Foundation LFD121 Secure Software — 16h)*

> **Marco final do repo:** Fecha a **Evolução v2 (Pleno + Cibersegurança)** sem criar outro projeto.

**Objetivo:** Provar engenharia de produção tolerante a falhas e segurança de aplicações.
- **O que adicionar sobre a `v1.0`:**
  - **Idempotência** nos webhooks/filas (tabela de chaves de deduplicação) + **Dead-Letter Queue (DLQ)** + **Circuit Breaker** em chamadas externas.
  - 1 migration no Alembic executada no padrão **Expand-and-Contract** (*zero-downtime*) documentada.
  - Painel de **SLIs / SLOs / Error Budget** no Grafana + 3 **ADRs** em `docs/adr/` justificando trade-offs.
  - **AppSec Pleno:** Threat Modeling (**STRIDE**) em `docs/SECURITY.md`, geração de **SBOM**, **SAST (`bandit`/`semgrep`)** e **DAST (`OWASP ZAP` baseline)** no CI.
- **Critério de pronto:** `git tag v2.0.0` com `docs/SECURITY.md`, ADRs e pipeline DevSecOps verde.
- **Post LinkedIn #4:** *"Como evoluí a mesma API de v1.0 para nível produção/AppSec (DLQ, idempotência, zero-downtime migration e STRIDE)"* (citando `LFD121`).
