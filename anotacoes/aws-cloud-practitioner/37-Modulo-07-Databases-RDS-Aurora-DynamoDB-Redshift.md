---
tags: [aws, modulo-7, databases, rds, aurora, dynamodb, redshift, dms]
---

# 37. Módulo 7 — Databases na AWS (RDS, Aurora, DynamoDB, Redshift e DMS)

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Principais Serviços de Banco de Dados
| Serviço | Tipo | Melhor Caso de Uso |
|---|---|---|
| **Amazon RDS** | Relacional gerenciado (PostgreSQL, MySQL, MariaDB, Oracle, SQL Server) | Apps transacionais SQL sem gerenciar patches/backups do OS |
| **Amazon Aurora** | Relacional compatível com MySQL/PostgreSQL (até 5x/3x mais rápido) | Alta performance, replicação multi-AZ automática e custo menor que bancos comerciais |
| **Amazon DynamoDB** | NoSQL chave-valor **serverless** | Latência de milissegundos em qualquer escala, schema flexível |
| **Amazon Redshift** | Data Warehouse analítico (OLAP) | Analytics em larga escala / BI sobre petabytes |
| **Amazon ElastiCache** | Cache in-memory (Redis / Valkey / Memcached) | Reduzir carga de leitura no banco e acelerar respostas |
| **AWS DMS** (*Database Migration Service*) | Migração de bancos (homogênea ou heterogênea) | Migrar bancos para a AWS com **mínimo downtime** |

```mermaid
flowchart TD
    DB{"Qual Banco AWS?"}
    DB -->|"SQL Transacional"| RDS["Amazon RDS / Amazon Aurora"]
    DB -->|"NoSQL Serverless ms"| DDB["Amazon DynamoDB"]
    DB -->|"Data Warehouse / BI"| RS["Amazon Redshift"]
    DB -->|"Cache In-Memory"| EC["Amazon ElastiCache"]
    DB -->|"Migrar Banco"| DMS["AWS DMS"]
```

## Pegadinha de Prova & Ponte 110%
- **Pegadinha:** **DynamoDB** é *serverless* (sem provisionar servidores); **Redshift** é para *analytics/data warehouse* (não transacional).
- **Projeto 01 & 04:** PostgreSQL no **Amazon RDS**, cache Redis no **ElastiCache** e SQL analítico equivalente ao **Redshift**.
