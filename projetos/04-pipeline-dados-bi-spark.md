# Projeto 04 — Pipeline de Dados End-to-End (ETL + dbt + DuckDB + PySpark + BI)

> **Objetivo:** Cobrir a trilha completa de Engenharia/Análise de Dados (SQL analítico, ETL, qualidade com Pandera, modelagem Star Schema, DuckDB local-first, dbt, Spark e BI) em um único pipeline reproduzível.

## Base do Projeto
Pipeline analítico completo sobre um dataset público real: ingestão em Parquet, validação rigorosa de schema, testes locais rápidos com **DuckDB**, transformação dimensional (Kimball/Star Schema) em **PostgreSQL + dbt Core**, processamento distribuído em **PySpark**, comparação tabular ML (`XGBoost`/`LightGBM`) e dashboard executivo.

## Cursos E1 que Alimentam este Projeto
- **Provas & Certificados:** HackerRank SQL (Basic/Interm./Adv.) · Databricks Fundamentals Accreditation · dbt Fundamentals (dbt Learn) · Kaggle Learn (Pandas, Adv. SQL, Interm. ML, Computer Vision) · Google Cloud Skills Boost (BigQuery) · IBM SkillsBuild Data Fundamentals · IBM Cognitive Class R

## Tecnologias & Stack
- **ETL & Qualidade:** Python, Polars & Pandas, **Pandera** (validação de schema, nulos e anomalias)
- **Local-First Analytics (Mercado 2026):** **DuckDB** consultando arquivos **Parquet** (e tabela exemplo em formato aberto tipo Iceberg/Delta) para rodar testes do pipeline localmente sem custo de nuvem
- **Banco, Modelagem & SQL Analítico:** PostgreSQL 16 (CTEs, Window Functions, `EXPLAIN ANALYZE`) + modelo **Star Schema (fato + dimensões)** documentado
- **Orquestração & Transformação:** Prefect (fluxo com retries) + **dbt Core** (`staging` -> `marts` + testes de integridade)
- **Big Data & Tabular ML:** Job PySpark no Databricks + experimento comparando `scikit-learn` vs **`LightGBM`/`XGBoost`** com validação temporal (e tracking MLflow local)
- **BI & Cloud:** Metabase em Docker conectado ao Postgres + camada raw/curated no GCP Cloud Storage (ou AWS S3)

## Metodologia & Entregáveis
1. **Arquitetura Medallion (Bronze -> Silver -> Gold):** arquivos Parquet validados com Pandera antes de alimentar o modelo estrela no Postgres/dbt.
2. **Pasta `sql-analytics/`:** 15–30 queries analíticas documentadas (CTEs, `ROW_NUMBER`, `LAG/LEAD`, rolling averages) com análise de `EXPLAIN ANALYZE`.
3. **Dashboard executivo:** prints limpos do Metabase + diagrama Mermaid da arquitetura e linhagem dbt no README.

## Gaps Resolvidos (8 P0/P1 + 4 P2/2026)
- **P0:** `#4` PostgreSQL 16, `#18` SQL Analítico (CTEs/Window Functions), `#19` Pandas & Polars para ETL
- **P1:** `#22` Databricks & Apache Spark (PySpark), `#28` GCP Cloud Storage, `#31` Orquestração / Pipelines (Prefect / dbt), `#34` Visualização & BI (Metabase), `#58` Validação de Qualidade de Dados (`Pandera`)
- **P2 & Mercado 2026:** `#67` Data Warehouses / **DuckDB local-first sobre Parquet**, `#68` MLOps (`MLflow`), `#78` Modelagem Dimensional (Star Schema / Kimball), `#90` Boosting (`XGBoost`/`LightGBM`)

## Evolução v2 — Nível Pleno (Upgrade no Mesmo Repo — Foco ML & MLOps)
> *Fazer somente após fechar a v1 acima — transforma o pipeline de dados em plataforma completa de ML em produção.*
- **Engenharia de Dados Pleno:** implementar **SCD Type 2** (histórico de dimensões no dbt), **backfill idempotente** parametrizado por data e **Data Contracts** versionados bloqueando dados quebrados na entrada.
- **Feature Engineering & Explicabilidade (ML):** adicionar pipeline reprodutível de *Feature Engineering* + análise de explicabilidade com **SHAP values** no `LightGBM`/`XGBoost`, além de série temporal (*Time Series forecasting*) se o dataset permitir.
- **MLOps & Drift Monitoring:** configurar **Evidently AI** (ou equivalente) para detectar **Data Drift / Model Drift**, registrar artefatos e versões no **MLflow Model Registry** (ou Azure ML `DP-3007`) com critério automatizado de promoção do modelo.

---

## Instruções de Feedback & Retorno (Salvar neste folder)
Ao avançar ou concluir este projeto, registre suas anotações **aqui mesmo** (e salve prints do Metabase/planos SQL em `Crescimento-em-Tecnologia/anotacoes/projeto-04/`).

- **Status:** `[ ] Não iniciado` | `[ ] Em andamento` | `[ ] Concluído`
- **Link do repositório / Databricks notebook:** 
- **Métricas reais para o CV:** (ex.: volume de linhas processadas, ganho de tempo DuckDB/Polars, nº de testes Pandera/dbt)
- **Principais aprendizados / dificuldades:**
  - 
- **Queries e insights de destaque:**
  - 
- **Próximo passo ao retomar:**
  - 
