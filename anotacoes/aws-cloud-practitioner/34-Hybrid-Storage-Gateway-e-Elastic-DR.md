---
tags: [aws, modulo-6, storage, storage-gateway, disaster-recovery]
---

# 34. Storage Híbrido: AWS Storage Gateway e Elastic Disaster Recovery

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Conceitos-Chave
- **AWS Storage Gateway:** solução de armazenamento **híbrido** que conecta aplicações on-premises ao armazenamento em nuvem da AWS mantendo acesso local de baixa latência (via cache local).
  - **File Gateway:** oferece interface de arquivos diretamente para objetos no **Amazon S3**, ideal para migração gradual de arquivos locais sem interromper fluxos de trabalho existentes.
- **AWS Elastic Disaster Recovery (DRS):** minimiza downtime e perda de dados com **replicação contínua** e recuperação rápida *point-in-time* de aplicações on-premises e em nuvem, usando armazenamento acessível e computação mínima até o momento do desastre.

```mermaid
flowchart LR
    OnPrem["Apps On-Premises"] <-->|"Cache local (baixa latência)"| FG["Storage Gateway (File Gateway)"]
    FG <--> S3["Amazon S3"]
    OnPrem -->|"Replicação contínua"| DRS["AWS Elastic Disaster Recovery"]
```

## Pegadinha de Prova
- **Migrar arquivos locais gradualmente para S3 mantendo acesso local de baixa latência** = **AWS Storage Gateway – File Gateway**.

## Ponte 110% (Entrevista EN + Projetos)
- **Projeto 05 (Backup & DR):** conectar o conceito de RTO/RPO do seu script de restore ao **AWS Elastic Disaster Recovery** (replicação contínua point-in-time).
- **Entrevista EN:** *"How can an on-premises team adopt S3 gradually without breaking local file workflows?"* → *"Deploy AWS Storage Gateway (File Gateway) to expose S3 as a local file interface with low-latency caching."*
