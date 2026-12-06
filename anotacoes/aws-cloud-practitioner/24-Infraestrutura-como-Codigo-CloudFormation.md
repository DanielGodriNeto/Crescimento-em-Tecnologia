---
tags: [aws, modulo-4, cloudformation, iac, automation]
---

# 24. Infraestrutura como Código (IaC) e AWS CloudFormation

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## O Que É AWS CloudFormation?
- Serviço de **Infrastructure as Code (IaC)** da AWS: você modela e provisiona toda a sua infraestrutura (EC2, bancos, filas, VPCs) usando **templates de código** (YAML/JSON) em vez de clicar manualmente no Console.
- **Benefícios:** automação, redução de erros humanos, **consistência e repetibilidade** ao implantar a mesma arquitetura em múltiplas AWS Regions ou ambientes (dev/staging/prod).

```mermaid
flowchart LR
    T["Template YAML/JSON"] --> CF["AWS CloudFormation"]
    CF --> R1["Region 1 (Web + DB + SQS)"]
    CF --> R2["Region 2 (Idêntica)"]
```

## Pegadinha de Prova
- Precisa implantar uma app multi-camadas em **múltiplas Regions** de forma consistente, repetível e sem erro manual? Sempre escolha **IaC / AWS CloudFormation** (nunca Console manual).

## Ponte 110% (Projeto 05)
- No **Projeto 05 (Lab Infra)**, versionar toda a infra como código (IaC/manifestos) em Git aplica exatamente esse princípio.
