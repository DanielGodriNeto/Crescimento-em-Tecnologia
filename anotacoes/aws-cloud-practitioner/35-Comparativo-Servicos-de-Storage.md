---
tags: [aws, modulo-6, storage, comparativo, arquitetura]
---

# 35. Comparativo Geral de Serviços de Storage na AWS

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Guia Rápido de Decisão
- **Disco persistente para 1 EC2 (com snapshots):** [[31-Block-Storage-EBS-e-Instance-Store|Amazon EBS]]
- **Disco temporário ultrarrápido (dados perdidos ao parar EC2):** [[31-Block-Storage-EBS-e-Instance-Store|EC2 Instance Store]]
- **Objetos ilimitados, vídeos, imagens, URLs públicas/privadas:** [[32-Object-Storage-Amazon-S3-e-Classes|Amazon S3]]
- **Sistema de arquivos compartilhado Linux (NFS) para várias EC2:** [[33-File-Storage-EFS-e-FSx|Amazon EFS]]
- **Compartilhamento Windows (SMB + Active Directory + deduplicação):** [[33-File-Storage-EFS-e-FSx|Amazon FSx for Windows File Server]]
- **Migração gradual on-premises → S3 com cache local:** [[34-Hybrid-Storage-Gateway-e-Elastic-DR|AWS Storage Gateway (File Gateway)]]
- **Recuperação rápida point-in-time contra desastres:** [[34-Hybrid-Storage-Gateway-e-Elastic-DR|AWS Elastic Disaster Recovery]]

```mermaid
flowchart TD
    S["Qual tipo de Storage?"] --> B["Block: EBS (persistente) / Instance Store (temp)"]
    S --> O["Object: Amazon S3 (ilimitado, URLs, Lifecycle)"]
    S --> F["File: EFS (Linux NFS) / FSx (Windows SMB, Lustre)"]
    S --> H["Hybrid & DR: Storage Gateway / Elastic DR"]
```

## Pegadinha de Prova
- **EBS** anexa a 1 EC2 por vez (Block); **EFS** é compartilhado por múltiplas EC2 Linux simultaneamente (File); **S3** é acessado via web/URLs (Object).

## Ponte 110% (Entrevista EN)
- **Entrevista EN:** *"Block vs. Object vs. File storage on AWS?"* → *"Block (EBS/Instance Store) for EC2 OS/DB volumes; Object (S3) for unlimited web-accessible files and backups; File (EFS/FSx) for shared network file systems."*
