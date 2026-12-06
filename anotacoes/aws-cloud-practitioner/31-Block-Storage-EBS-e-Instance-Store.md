---
tags: [aws, modulo-6, storage, ebs, instance-store, snapshots]
---

# 31. Block Storage: Amazon EBS, Snapshots e EC2 Instance Store

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Conceitos-Chave
- **Amazon EBS (Elastic Block Store):** volumes de armazenamento em bloco **persistentes** anexados a instâncias EC2. Sobrevivem ao *stop* e *terminate* da instância, podem ser anexados/desanexados e redimensionados sem interromper a instância.
- **EBS Snapshots:** cópias *point-in-time* (incrementais) de volumes EBS — usadas para backups regulares, criar ambientes duplicados de teste e recuperação de desastres (DR).
- **Amazon EC2 Instance Store:** armazenamento em bloco **temporário** fisicamente anexado ao host da EC2. Oferece a **maior performance de I/O possível**, mas os dados **são perdidos** se a instância for parada ou encerrada.
