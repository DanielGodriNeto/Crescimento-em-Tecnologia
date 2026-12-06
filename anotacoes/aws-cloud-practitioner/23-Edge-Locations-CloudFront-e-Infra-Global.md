---
tags: [aws, modulo-4, edge-locations, cloudfront, global-infrastructure]
---

# 23. Edge Locations e Infraestrutura Global Avançada

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Relação: Regions vs. Availability Zones vs. Edge Locations
- **AWS Regions:** áreas geográficas físicas que contêm **3+ Availability Zones** isoladas.
- **Availability Zones (AZs):** 1 ou mais data centers discretos dentro de uma Region.
- **Edge Locations:** ficam **fora das AWS Regions** (espalhadas em dezenas de cidades pelo mundo) e servem para **fazer cache de conteúdo frequentemente acessado** (via **Amazon CloudFront**), entregando dados com menor latência e maior velocidade de transferência.

```mermaid
flowchart LR
    U["Usuário Final"] -->|"baixa latência (cache)"| EDGE["Edge Location (Fora da Region)"]
    EDGE -.->|"cache miss"| REG["AWS Region (3+ AZs)"]
```

## Pegadinha de Prova
- **Edge Locations NÃO ficam dentro de AZs** — elas ficam **fora das AWS Regions** para ficar o mais perto possível do usuário final.
