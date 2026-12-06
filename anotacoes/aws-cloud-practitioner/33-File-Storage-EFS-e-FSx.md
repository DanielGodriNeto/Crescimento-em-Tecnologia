---
tags: [aws, modulo-6, storage, efs, fsx, file-storage]
---

# 33. File Storage: Amazon EFS e Amazon FSx

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Amazon EFS vs. Amazon FSx
| Serviço | Foco | Características-Chave |
|---|---|---|
| **Amazon EFS** (*Elastic File System*) | Sistema de arquivos gerenciado **elástico para Linux (NFS / POSIX)** | Múltiplas instâncias EC2 acessam simultaneamente; cresce e encolhe automaticamente sem planejamento de capacidade |
| **Amazon FSx** | Sistemas de arquivos gerenciados baseados em tecnologias consagradas | Suporta **Windows File Server** (SMB, Active Directory, deduplicação, latência sub-milissegundo), **Lustre**, **OpenZFS** e **NetApp ONTAP** |

```mermaid
flowchart TD
    F{"Sistema de Arquivos Compartilhado?"}
    F -->|"Linux / NFS / POSIX elástico"| EFS["Amazon EFS"]
    F -->|"Windows / SMB / Active Directory"| FSX["Amazon FSx for Windows File Server"]
```

## Pegadinha de Prova
- **Múltiplas EC2 Linux acessando o mesmo sistema de arquivos simultaneamente** = **Amazon EFS**.
- **SMB + Active Directory + deduplicação + latência sub-milissegundo** = **Amazon FSx for Windows File Server**.

## Ponte 110% (Entrevista EN + Projetos)
- **Projeto 05 (Suporte Corporativo):** saber que **FSx for Windows File Server** integra nativamente com Active Directory e SMB ajuda diretamente em entrevistas de infra/suporte Windows.
- **Entrevista EN:** *"EFS vs. FSx for Windows File Server — when to use each?"* → *"EFS for elastic POSIX/NFS Linux workloads shared across multiple EC2 instances; FSx for Windows for SMB, Active Directory integration, and sub-millisecond Windows file shares."*
