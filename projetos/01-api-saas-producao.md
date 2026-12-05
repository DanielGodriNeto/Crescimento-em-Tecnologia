# Projeto 01 — API SaaS Multi-Container em Produção

> **Objetivo:** Cobrir de uma só vez os gaps centrais de Backend Python, Banco Relacional, Auth, Cloud, Observabilidade e CI/CD.

## Base do Projeto
API REST assíncrona para gestão de tarefas/webhooks multi-usuário com filas em background, cache, rate limiting, métricas em tempo real e deploy real em nuvem (Free Tier).

## Tecnologias & Stack
- **Backend:** Python 3.12, FastAPI, Pydantic v2, `asyncio` + `httpx`, `mypy` (strict)
- **Banco & Migrations:** PostgreSQL 16, SQLAlchemy 2.0, Alembic
- **Auth & Segurança:** JWT (access + refresh token), OAuth2 Password/Bearer, hash Argon2/bcrypt
- **Cache & Filas:** Redis (cache + rate limiting) + worker assíncrono (RQ ou Celery)
- **Infra & Cloud:** Docker Compose (API + Postgres + Redis + Nginx HTTPS), deploy em AWS EC2/S3 (Free Tier) ou GCP Cloud Run
- **Observabilidade:** `structlog` (JSON logs), Prometheus + Grafana no Compose
- **Qualidade & CI:** `pytest` (mocks/fixtures), `pytest-cov` (>=80%), Postman/Newman no GitHub Actions (`ruff` + `mypy` + testes + build Docker)

## Metodologia & Entregáveis
1. **Arquitetura limpa:** regras de negócio puras no centro; banco, Redis e auth em adaptadores.
2. **API versionada (`/api/v1`)** com paginação cursor/offset e OpenAPI/Swagger limpo.
3. **README visual:** diagrama Mermaid no topo, badges de CI/cobertura e instruções `docker compose up`.

## Gaps P0/P1 Resolvidos (19)
- **P0:** `#001` AWS (EC2/S3/IAM), `#004` Docker Compose multi-container, `#014` Testes de Contrato/API, `#015` Cobertura (`pytest-cov`), `#024` FastAPI + Pydantic, `#026` JWT & OAuth2, `#039` PostgreSQL 16
- **P1:** `#009` Nginx/HTTPS, `#019` Mocks/Fixtures, `#029` Python Async, `#030` `mypy` strict, `#031` Filas/Mensageria, `#032` Redis Cache/Rate Limit, `#038` Design/Versionamento de APIs, `#043` Migrations (Alembic), `#044` ORM (SQLAlchemy 2.0), `#091` GitHub Actions avançado, `#092` Logging JSON, `#093` Prometheus & Grafana

---

## Instruções de Feedback & Retorno (Salvar neste folder)
Ao avançar ou concluir este projeto, registre suas anotações **aqui mesmo** (e, se gerar relatórios/prints extras, salve em `Crescimento-em-Tecnologia/anotacoes/projeto-01/`). Isso permite retomar a saga e atualizar seus currículos/portfólio com precisão depois.

- **Status:** `[ ] Não iniciado` | `[ ] Em andamento` | `[ ] Concluído`
- **Link do repositório / deploy:** 
- **Métricas reais para o CV:** (ex.: cobertura `pytest-cov` %, nº de endpoints, latência p95, uptime)
- **Principais aprendizados / dificuldades:**
  - 
- **Decisões técnicas e trade-offs:**
  - 
- **Próximo passo ao retomar:**
  - 
