# Projeto 04 — Pipeline de Dados End-to-End (ETL + dbt/Prefect + PySpark + BI)

> **Objetivo:** Cobrir a trilha completa de Engenharia/Análise de Dados (SQL analítico, ETL, qualidade, orquestração, Spark e BI) em um único pipeline reproduzível.

## Base do Projeto
Pipeline analítico completo sobre um dataset público real (ex.: dados de e-commerce, transporte ou mercado de trabalho): ingestão, limpeza, validação de schema, modelagem dimensional em SQL, processamento distribuído em Spark e dashboard executivo.

## Tecnologias & Stack
- **ETL & Qualidade:** Python, Polars & Pandas, Pandera (validação de schema e anomalias)
- **Banco & SQL Analítico:** PostgreSQL 16 (CTEs, Window Functions, particionamento e `EXPLAIN ANALYZE`)
- **Orquestração & Transformação:** Prefect (fluxo agendado com retries) + dbt Core (modelos `staging` -> `marts` + testes de integridade)
- **Big Data:** Notebook/job PySpark no Databricks Community Edition (mesmo domínio de dados)
- **BI & Cloud:** Metabase em Docker conectado ao Postgres + armazenamento de arquivos brutos/processados no GCP Cloud Storage (ou AWS S3)

## Metodologia & Entregáveis
1. **Arquitetura Medallion (Bronze -> Silver -> Gold):** dados brutos validados com Pandera antes de virar tabelas analíticas.
2. **Pasta `sql-analytics/`:** 15–30 queries analíticas documentadas (CTEs, `ROW_NUMBER`, `LAG/LEAD`, rolling averages) com análise de plano de execução.
3. **Dashboard executivo:** prints limpos do Metabase + diagrama da arquitetura no README.

## Gaps P0/P1 Resolvidos (8)
- **P0:** `#039` PostgreSQL 16, `#040` SQL Analítico (CTEs/Window Functions), `#045` Pandas & Polars para ETL
- **P1:** `#002` GCP Cloud Run / Storage, `#046` Databricks & Apache Spark (PySpark), `#047` Orquestração / Pipelines (Prefect / dbt), `#049` Visualização & BI (Metabase), `#052` Validação de Qualidade de Dados (Pandera)

---

## Instruções de Feedback & Retorno (Salvar neste folder)
Ao avançar ou concluir este projeto, registre suas anotações **aqui mesmo** (e salve prints do Metabase/planos SQL em `Crescimento-em-Tecnologia/anotacoes/projeto-04/`).

- **Status:** `[ ] Não iniciado` | `[ ] Em andamento` | `[ ] Concluído`
- **Link do repositório / Databricks notebook:** 
- **Métricas reais para o CV:** (ex.: volume de linhas processadas, ganho de tempo com Polars/índices, nº de testes Pandera/dbt)
- **Principais aprendizados / dificuldades:**
  - 
- **Queries e insights de destaque:**
  - 
- **Próximo passo ao retomar:**
  - 
