---
tags: [aws, modulo-6, storage, s3, object-storage, lifecycle]
---

# 32. Object Storage: Amazon S3, Storage Classes e Lifecycle

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Conceitos-Chave
- **Amazon S3 (Simple Storage Service):** armazenamento de **objetos** altamente escalável e durável para guardar e recuperar qualquer volume de dados de qualquer lugar da web via URLs/buckets.
- **S3 Storage Classes:** otimizam custo, disponibilidade e velocidade de acesso conforme o padrão de uso (acesso frequente, acesso infrequente, arquivamento Glacier).
- **Precificação das Storage Classes:** varia conforme **custo por GB armazenado**, **taxas de recuperação (retrieval fees)** e **duração mínima de armazenamento**.
- **S3 Lifecycle Policies:** automatizam a transição de objetos entre classes mais baratas ou a expiração ao longo do tempo.
