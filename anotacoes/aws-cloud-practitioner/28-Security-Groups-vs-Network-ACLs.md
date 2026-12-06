---
tags: [aws, modulo-5, security-groups, nacl, firewall, security]
---

# 28. Security Groups vs. Network ACLs (Stateful vs. Stateless)

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Firewall em Duas Camadas na VPC
| Característica | Security Group (SG) | Network ACL (NACL) |
|---|---|---|
| **Nível de atuação** | **Instância** (ex.: EC2) | **Subnet** inteira |
| **Estado** | **Stateful** (se libera entrada, a resposta de saída é liberada automaticamente) | **Stateless** (precisa liberar entrada **e** saída explicitamente) |
| **Tipos de regra** | Apenas regras **Allow** (por padrão bloqueia toda entrada e libera toda saída) | Regras **Allow e Deny** (avaliadas em ordem numérica) |

```mermaid
flowchart LR
    T["Tráfego"] --> NACL["Network ACL (Subnet · Stateless · Allow/Deny)"]
    NACL --> SG["Security Group (Instância · Stateful · Allow)"]
    SG --> EC2["EC2 Instance"]
```

## Shared Responsibility & Ponte 110% (Projeto 01 & 05)
- Configurar **Security Groups e Network ACLs** para proteger o tráfego na VPC é **100% responsabilidade do cliente** (*Security IN the Cloud* — [[05-Modelo-de-Responsabilidade-Compartilhada]]).
- No **Projeto 01**, o Security Group do PostgreSQL aceita porta `5432` **apenas** do Security Group da API FastAPI (nunca `0.0.0.0/0`).
