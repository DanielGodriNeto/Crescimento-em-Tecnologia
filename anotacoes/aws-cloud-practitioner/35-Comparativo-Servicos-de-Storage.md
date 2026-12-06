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
