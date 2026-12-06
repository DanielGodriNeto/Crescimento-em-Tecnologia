---
tags: [aws, modulo-5, vpc, subnets, igw, networking]
---

# 26. Amazon VPC, Subnets e Internet Gateway

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Conceitos-Chave
- **Amazon VPC (Virtual Private Cloud):** seção **logicamente isolada** da nuvem AWS onde você lança recursos dentro de uma rede virtual definida por você (controle total de faixas de IP, subnets e rotas).
- **Subnets (Sub-redes):** subdivisões de uma VPC para isolar recursos e controlar acesso:
  - **Public Subnet:** tem rota para um **Internet Gateway (IGW)** — usada para recursos que precisam de acesso público (ex.: web servers, load balancers).
  - **Private Subnet:** sem acesso direto à internet — usada para bancos de dados e backends internos.
- **Internet Gateway (IGW):** porta de entrada/saída que conecta sua VPC à internet pública.

```mermaid
flowchart LR
    INET["Internet Pública"] <--> IGW["Internet Gateway"]
    IGW <--> PUB["Public Subnet (Web / ELB)"]
    PUB <--> PRIV["Private Subnet (API / Banco)"]
```
