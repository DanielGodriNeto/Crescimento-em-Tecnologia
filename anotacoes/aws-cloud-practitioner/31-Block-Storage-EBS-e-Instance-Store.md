---
tags: [aws, modulo-6, storage, ebs, instance-store, snapshots]
---

# 31. Block Storage: Amazon EBS, Snapshots e EC2 Instance Store

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Conceitos-Chave
- **Amazon EBS (Elastic Block Store):** volumes de armazenamento em bloco **persistentes** anexados a instâncias EC2. Sobrevivem ao *stop* e *terminate* da instância, podem ser anexados/desanexados e redimensionados sem interromper a instância.
- **EBS Snapshots:** cópias *point-in-time* (incrementais) de volumes EBS — usadas para backups regulares, criar ambientes duplicados de teste e recuperação de desastres (DR).
- **Amazon EC2 Instance Store:** armazenamento em bloco **temporário** fisicamente anexado ao host da EC2. Oferece a **maior performance de I/O possível**, mas os dados **são perdidos** se a instância for parada ou encerrada.

```mermaid
flowchart LR
    EC2["Amazon EC2"] --> IS["Instance Store (Temporário · Máx I/O)"]
    EC2 --> EBS["Amazon EBS (Persistente)"]
    EBS -->|"Point-in-time"| SNAP["EBS Snapshots (Backup / DR / Testes)"]
```

## Pegadinha de Prova
- **Dados temporários de ML com máximo I/O (perdem-se ao parar EC2)** = **EC2 Instance Store**.
- **Volume persistente + redimensionar sem parar + backups incrementais** = **Amazon EBS + EBS Snapshots**.

## Ponte 110% (Entrevista EN + Projetos)
- **Projeto 01 & 05:** volumes EBS persistentes para a instância EC2 + snapshots automatizados como camada extra de DR além do `pg_dump`.
- **Entrevista EN:** *"When would you choose EC2 Instance Store over Amazon EBS?"* → *"For temporary, high-I/O scratch data like ML training buffers that do not need to survive instance stop or termination."*
