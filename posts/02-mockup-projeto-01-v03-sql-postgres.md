# Mockup Post 02 — Projeto 01 (`v0.3.0`: PostgreSQL 16 + SQLAlchemy 2.0 + Alembic) + HackerRank SQL

> **Status:** Métricas reais preenchidas após publicação da tag `v0.3.0` em `pulsehook-api` (falta apenas o link público do certificado HackerRank SQL se quiser incluí-lo no 1º comentário).  
> **Formato:** Carrossel PDF (6 slides) + legenda técnica curta + links apenas no 1º comentário.  
> **Foco de nicho (Grafo de Interesse):** Backend Python, PostgreSQL, SQLAlchemy 2.0 async, SQL Performance (`EXPLAIN ANALYZE`).

---

## 1. Roteiro do Carrossel PDF (6 Slides — o que gera *dwell time* e *saves*)

- **Slide 1 (Capa — gancho direto):**
  - Título: **Troquei memória por PostgreSQL 16 na API sem alterar uma única rota FastAPI**
  - Subtítulo: `pulsehook-api (v0.3.0) · SQLAlchemy 2.0 Async · Alembic · EXPLAIN ANALYZE`
  - Visual: fundo escuro limpo, badge (*Projeto 01 · v0.3.0 · Evolução incremental*).
- **Slide 2 (Por que a troca não quebrou os endpoints):**
  - Na `v0.2.0`, os repositórios já falavam com `Protocol` ports (`TaskRepository` e `WebhookRepository` em `src/pulsehook/domain/ports.py`).
  - Na `v0.3.0`, bastou implementar os adaptadores SQLAlchemy 2.0 async + PostgreSQL 16 no Docker Compose, preservando os 12 contratos OAS 3.1 originais e expandindo para 14 rotas com `/api/v1/analytics/*`.
- **Slide 3 (Schema, Migrations e Docker Compose):**
  - Serviço PostgreSQL 16 (`postgres:16-alpine`) com volume persistente e `healthcheck` (`pg_isready`) no `docker-compose.yml`.
  - Tabelas, constraints (`CHECK`/`UNIQUE`) e índices compostos/GIN versionados via **Alembic**, rodando `upgrade head -> downgrade base -> upgrade head` do zero no GitHub Actions.
  - Paginação por cursor Base64url `(created_at, id)` executada direto no índice do banco (sem `OFFSET` degradando em tabelas grandes).
- **Slide 4 (Decisão técnica real / `EXPLAIN ANALYZE` antes vs. depois):**
  - **"O que o `EXPLAIN (ANALYZE, BUFFERS)` revelou em 50.000 linhas no PostgreSQL 16"**
  - Plano real salvo em `docs/sql-explain.md`:
    - Endpoints analíticos: `GET /api/v1/analytics/tasks` e `GET /api/v1/analytics/webhooks` (CTEs + `SUM() OVER ()`, `RANK() OVER`, `DENSE_RANK() OVER` — 50k linhas agregadas em `11.036 ms`).
    - Query keyset + filtro `status` antes do índice: `Seq Scan + top-N heapsort` / custo `2223.78` / `1,180` buffers / **`6.012 ms`**.
    - Depois do índice composto (`ix_tasks_created_id_desc`): `Index Scan` / custo `11.65` / `5` buffers / **`0.053 ms`** (**113.4x mais rápido**).
- **Slide 5 (Números reais medidos na `v0.3.0`):**
  - Cobertura `pytest --cov=pulsehook` (branch + line vs PG16): **`92.37%`** (meta `>= 80%`)
  - Testes automatizados (`pytest` + `schemathesis` contra Postgres 16 real): **`56/56`** passando
  - Migrations Alembic do zero no CI: **`0`** erros (`upgrade -> downgrade -> upgrade`)
  - `mypy --strict` (37 arquivos) + `ruff` (44 arquivos): **`0`** erros / **`0`** issues
  - Contrato E2E Newman sobre HTTPS (PG16 + Nginx TLS 1.3): **`14/14`** requests, **`23/23`** assertions, latência média **`14ms`**
- **Slide 6 (Prova + CTA):**
  - "Mais um degrau do mesmo repositório (`v0.2.0 -> v0.3.0`), agora consolidando **HackerRank SQL (Basic / Intermediate / Advanced)** na prática."
  - CTA: "Link da release `v0.3.0`, arquivo `docs/sql-explain.md` e certificado SQL estão no **1º comentário**. Em projetos Python assíncronos, vocês preferem SQLAlchemy Core/ORM 2.0 ou queries SQL puras com `asyncpg`?"

---

## 2. Copy da Legenda (Sem Links Externos no Corpo)

```text
Um bom teste de arquitetura limpa é trocar o banco de dados sem precisar reescrever a camada HTTP.

Na v0.2.0 da pulsehook-api, deixei os repositórios isolados atrás de Protocol ports em Python rodando em memória. Agora, na v0.3.0, pluguei o PostgreSQL 16 de verdade — e nenhuma rota do FastAPI precisou mudar de contrato.

O que mudou nessa evolução:

1. Persistência assíncrona real: PostgreSQL 16 com healthcheck no Docker Compose + repositórios em SQLAlchemy 2.0 (asyncpg) cumprindo os mesmos Protocol ports da v0.2.0.
2. Migrations versionadas no CI: schema e índices gerenciados com Alembic, rodando upgrade -> downgrade -> upgrade do zero dentro do pipeline antes de rodar a suíte.
3. Queries analíticas com CTEs e Window Functions: adicionei 2 endpoints agregados (/api/v1/analytics/tasks e /api/v1/analytics/webhooks) e registrei o EXPLAIN (ANALYZE, BUFFERS) em 50.000 linhas no docs/sql-explain.md (keyset cursor caiu de 6.012ms para 0.053ms, redução de 1.180 para 5 buffers).
4. Mesma barra de qualidade: Schemathesis v4 contra Postgres real, Newman sobre HTTPS/TLS 1.3 (23/23 assertions, 14ms médios), mypy --strict e 92.37% de cobertura no pytest-cov.

Fechei essa entrega logo após concluir a trilha de SQL no HackerRank para não deixar o certificado só no papel.

Em APIs FastAPI com Postgres, você vai de SQLAlchemy 2.0 ORM ou prefere escrever SQL direto com asyncpg?

(Código da tag v0.3.0, plano EXPLAIN ANALYZE e certificado verificável estão no primeiro comentário.)

#Python #PostgreSQL #SQLAlchemy #FastAPI #Backend #SQL
```

---

## 3. Texto do 1º Comentário (Postar logo após publicar)

```text
Links da release v0.3.0 e das validações citadas no post:

• Release v0.3.0 (pulsehook-api): https://github.com/DanielGodriNeto/pulsehook-api/releases/tag/v0.3.0
• Relatório EXPLAIN ANALYZE (docs/sql-explain.md): https://github.com/DanielGodriNeto/pulsehook-api/blob/v0.3.0/docs/sql-explain.md
• Certificado HackerRank SQL: [LINK_CERTIFICADO_HACKERRANK_SQL]
```

---

## 4. Registro Pós-Publicação (Preencher após postar)

- **Data/hora da publicação:**
- **Link do post:**
- **Impressões (24h / 7d):**
- **Salvamentos (Saves) / Comentários / Abordagens de recrutadores:**
- **Aprendizados para o Post 03:**
