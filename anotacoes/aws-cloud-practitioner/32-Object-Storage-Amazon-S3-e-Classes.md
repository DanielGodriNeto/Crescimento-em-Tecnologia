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

```mermaid
flowchart LR
    Obj["Objetos (Imagens, Vídeos, Backups)"] --> S3["Amazon S3 Bucket"]
    S3 -->|"Lifecycle Policy"| IA["Acesso Infrequente"]
    IA -->|"Lifecycle Policy"| GL["S3 Glacier (Arquivamento)"]
```

## Pegadinha de Prova
- **Precificação das S3 Storage Classes:** não depende apenas da Region — varia por **custo/GB + taxas de retrieval + duração mínima de armazenamento**.
