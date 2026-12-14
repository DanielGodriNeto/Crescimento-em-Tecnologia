# Projeto 04 — Plano Incremental por Versão (1 Curso = 1 Release)

> **Regra do jogo:** Você **não** espera terminar todos os cursos para codar, e **não** cria um repositório novo por curso. Cada curso concluído destrava uma nova release (`git tag`) no **mesmo repositório** do Pipeline de Dados End-to-End (`Projeto 04`), com PR próprio, métricas novas e matéria-prima para post no LinkedIn seguindo [`posts/INSTRUCOES-POSTS-LINKEDIN.md`](../posts/INSTRUCOES-POSTS-LINKEDIN.md).

| Release | Curso / Certificado vinculado | Status do curso | Foco da entrega no código |
| :-: | :--- | :-: | :--- |
| **`v0.1`** | **HackerRank SQL (Basic ✅ / Interm. / Adv.) + Kaggle Pandas / Adv. SQL** | ✅ **Parcial (SQL Basic)** | Medallion (Bronze/Silver Parquet), ETL Polars/Pandas, validação **Pandera**, **DuckDB** local-first e `sql-analytics/` (15–30 queries + `EXPLAIN ANALYZE`) |
| **`v0.2`** | **dbt Fundamentals (dbt Learn)** | ⏳ Fila E1 | Modelagem **Star Schema (Kimball)** no PostgreSQL 16 + **dbt Core** (`staging` → `marts` + testes de integridade) + orquestração **Prefect** |
| **`v0.3`** | **Databricks Fundamentals ✅ + Data Engineering** | ⏳ Em andamento | Job distribuído em **PySpark** no Databricks lendo/escrevendo camada curated (Delta/Parquet) |
| **`v0.4`** | **Google Cloud Skills Boost (BigQuery) + IBM Data Fundamentals** | ⏳ Fila E1 | Camada raw/curated na nuvem (GCP Cloud Storage ou AWS S3) + dashboard executivo no **Metabase** (Docker) |
| **`v1.0`** | **Kaggle Intermediate ML (+ IBM Cognitive Class R opcional)** | ⏳ Fila E1 | Experimento tabular `scikit-learn` vs `LightGBM`/`XGBoost` com validação temporal + tracking local **MLflow** |
| **`v2.0`** | **Evolução Pleno — Data Contracts, SHAP & Drift Monitoring** | ⏳ Pleno | **SCD Type 2** no dbt, backfill idempotente, Data Contracts versionados, **SHAP values**, **Evidently AI** e MLflow Model Registry |

---

## `v0.1` — Ingestão Parquet, Qualidade Pandera, DuckDB & SQL Analítico *(Cursos: HackerRank SQL ✅ + Kaggle Pandas/Adv. SQL)*

**Objetivo:** Montar a fundação Medallion local-first com validação de qualidade antes de qualquer banco em nuvem.
- **O que construir:**
  - Camada **Bronze → Silver** em arquivos **Parquet** sobre dataset público real, processados com **Python (Polars & Pandas)**.
  - Validação rigorosa de schema, nulos e anomalias com **Pandera** + testes unitários em `pytest`.
  - Consultas locais rápidas com **DuckDB** direto sobre Parquet (sem custo de nuvem).
  - Pasta **`sql-analytics/`** com 15–30 queries analíticas (CTEs, `ROW_NUMBER`, `LAG/LEAD`, *rolling averages*) + `EXPLAIN ANALYZE`.
- **Critério de pronto:** `git tag v0.1.0` publicada, testes Pandera/DuckDB verdes no CI e relatório de tempo Polars/DuckDB no README.
- **Post LinkedIn #1:** Carrossel conectando **HackerRank SQL** ao pipeline real em **Parquet + Pandera + DuckDB**.

---

## `v0.2` — Modelagem Star Schema, dbt Core & Orquestração Prefect *(Curso: dbt Fundamentals — dbt Learn)*

**Objetivo:** Estruturar a camada Gold dimensional com linhagem rastreável e orquestração com retries.
- **O que adicionar sobre a `v0.1`:**
  - Serviço **PostgreSQL 16** em Docker recebendo os dados validados da camada Silver.
  - Projeto **dbt Core** (`staging` → `marts`) implementando modelo **Star Schema (fato + dimensões Kimball)** + testes de integridade (`unique`, `not_null`, `relationships`).
  - Fluxo orquestrado com **Prefect** com retries configurados + diagrama Mermaid da arquitetura e linhagem dbt no README.
- **Critério de pronto:** `git tag v0.2.0`, `dbt build` (run + test) passando do zero no CI.
- **Post LinkedIn #2:** *"Transformando Parquet em Star Schema testado com dbt Core + Prefect"* (citando dbt Fundamentals).

---

## `v0.3` — Processamento Distribuído PySpark *(Cursos: Databricks Fundamentals ✅ + Data Engineering em andamento)*

**Objetivo:** Provar processamento distribuído real sobre os mesmos dados do pipeline.
- **O que adicionar sobre a `v0.2`:**
  - Notebook/job **PySpark** no **Databricks** (reprodutível também com PySpark local em testes) lendo Bronze/Silver e gravando camada **Gold** em formato aberto (**Delta / Parquet**).
  - Comparativo de particionamento e tempo de execução documentado no repositório.
- **Critério de pronto:** `git tag v0.3.0` com link do notebook Databricks e testes locais do job PySpark passando no CI.

---

## `v0.4` — Storage em Nuvem & Dashboard Executivo BI *(Cursos: Google Cloud Skills Boost BigQuery + IBM Data Fundamentals)*

**Objetivo:** Publicar armazenamento raw/curated em nuvem e entregar camada visual executiva no Metabase.
- **O que adicionar sobre a `v0.3`:**
  - Integração das camadas raw/curated com **GCP Cloud Storage** (ou **AWS S3**) via scripts reprodutíveis.
  - **Metabase** em Docker conectado ao PostgreSQL 16 servindo o Star Schema da `v0.2`.
  - Prints limpos do dashboard executivo + métricas de negócio documentadas no `README.md`.
- **Critério de pronto:** `git tag v0.4.0` com compose Metabase + Postgres documentado e prints no README.

---

## `v1.0` — Boosting Tabular, Validação Temporal & MLflow *(Curso: Kaggle Intermediate ML)*

> **Marco importante:** Fecha integralmente a **v1 (nível Estágio/Júnior)** do [`04-pipeline-dados-bi-spark.md`](04-pipeline-dados-bi-spark.md).

**Objetivo:** Conectar o Data Warehouse a um experimento tabular rigoroso com tracking de experimentos.
- **O que adicionar sobre a `v0.4`:**
  - Experimento comparando baseline `scikit-learn` vs **`LightGBM` / `XGBoost`** usando **validação temporal** (sem *data leakage*).
  - Tracking de parâmetros, métricas e artefatos no **MLflow** local.
  - Métricas medidas registradas no `README.md` (volume de linhas, tempo DuckDB/Polars, testes Pandera/dbt, score do modelo).
- **Critério de pronto:** `git tag v1.0.0`, experimento reproduzível com seed fixa e métricas completas no README.
- **Post LinkedIn #3:** Release `v1.0.0` end-to-end (Polars + Pandera + DuckDB + dbt + PySpark + Metabase + LightGBM/MLflow).

---

## `v2.0` — Upgrade Nível Pleno: SCD Type 2, Data Contracts, SHAP & Drift *(Evolução Pleno — ML & MLOps)*

> **Marco final do repo:** Fecha a **Evolução v2 (Pleno)** sem criar outro projeto.

**Objetivo:** Elevar o pipeline para plataforma de dados e ML resiliente a mudanças de schema e degradação de modelo.
- **O que adicionar sobre a `v1.0`:**
  - **Engenharia de Dados Pleno:** **SCD Type 2** no dbt (histórico de dimensões), **backfill idempotente** parametrizado por data e **Data Contracts** versionados bloqueando entrada inválida.
  - **Explicabilidade (ML):** pipeline reprodutível de *Feature Engineering* + análise com **SHAP values** no `LightGBM`/`XGBoost` (e *Time Series forecasting* se aplicável).
  - **MLOps & Drift Monitoring:** **Evidently AI** detectando **Data Drift / Model Drift** + promoção automatizada no **MLflow Model Registry**.
- **Critério de pronto:** `git tag v2.0.0` com relatório Evidently/SHAP salvo em `docs/` e testes de contrato/backfill verdes no CI.
- **Post LinkedIn #4:** *"De ETL simples a plataforma MLOps: SCD Type 2, Data Contracts, SHAP e Drift com Evidently AI"*.
