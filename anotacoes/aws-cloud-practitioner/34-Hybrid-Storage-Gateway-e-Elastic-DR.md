---
tags: [aws, modulo-6, storage, storage-gateway, disaster-recovery]
---

# 34. Storage Híbrido: AWS Storage Gateway e Elastic Disaster Recovery

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Conceitos-Chave
- **AWS Storage Gateway:** solução de armazenamento **híbrido** que conecta aplicações on-premises ao armazenamento em nuvem da AWS mantendo acesso local de baixa latência (via cache local).
  - **File Gateway:** oferece interface de arquivos diretamente para objetos no **Amazon S3**, ideal para migração gradual de arquivos locais sem interromper fluxos de trabalho existentes.
- **AWS Elastic Disaster Recovery (DRS):** minimiza downtime e perda de dados com **replicação contínua** e recuperação rápida *point-in-time* de aplicações on-premises e em nuvem, usando armazenamento acessível e computação mínima até o momento do desastre.
