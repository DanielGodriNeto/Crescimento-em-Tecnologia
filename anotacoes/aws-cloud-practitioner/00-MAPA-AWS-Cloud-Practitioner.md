---
tags: [aws, cloud-practitioner, moc, mapa]
curso: AWS Cloud Practitioner Essentials
progresso: 26% (Módulos 1 e 2 concluídos)
---

# Mapa do Curso — AWS Cloud Practitioner Essentials

> **Escopo atual:** **Módulo 1 (Introduction to the Cloud)** + **Módulo 2 (Compute in the Cloud)** concluídos.
> **Extras 110%:** [[CHEATSHEET-AWS-Cloud-Practitioner]] · `anki-aws-cloud-practitioner.csv` · `mapa-interativo.html` · Learn Harness SRS sincronizado.

## Grafo Global de Conceitos (Módulos 1 & 2)

```mermaid
flowchart TD
    M1["Módulo 1: Intro to Cloud"] --> CS["01. Cliente-Servidor & Pay-as-you-go"]
    M1 --> DEF["02. Definição & Deploy Models"]
    M1 --> BEN["03. 6 Benefícios AWS"]
    M1 --> INFRA["04. Infraestrutura Global"]
    M1 --> SRM["05. Shared Responsibility"]
    M1 --> REAL["06. Caso Real: E-commerce"]

    M2["Módulo 2: Compute in the Cloud"] --> EC2["08. Intro EC2 & Multi-tenancy"]
    M2 --> TYPES["09. 5 Famílias EC2"]
    M2 --> PROV["10. Console, CLI & SDK"]
    M2 --> DEMO["11. Demo EC2 & AMI"]
    M2 --> PRICE["12. 5 Preços EC2"]
    M2 --> ASG["13. EC2 Auto Scaling"]
    M2 --> ELB["14. Elastic Load Balancing"]
    M2 --> MSG["15. SQS & SNS (Loosely Coupled)"]

    INFRA --> ELB
    SRM --> PROV
    DEMO -->|"AMI consistente"| ASG
    ASG <-->|"instâncias + tráfego"| ELB
    ELB --> MSG
```

## Módulo 1 — Introduction to the Cloud
1. [[01-Modelo-Cliente-Servidor-e-Pay-As-You-Go]]
2. [[02-Definicao-Cloud-e-Modelos-de-Deploy]]
3. [[03-Seis-Beneficios-da-Nuvem-AWS]]
4. [[04-Infraestrutura-Global-AWS]]
5. [[05-Modelo-de-Responsabilidade-Compartilhada]]
6. [[06-Cloud-no-Mundo-Real-Ecommerce]]
7. [[07-Simulado-Modulo-1]] (8 oficiais + 4 simuladas)

## Módulo 2 — Compute in the Cloud
8. [[08-Introducao-Amazon-EC2]]
9. [[09-Tipos-de-Instancias-EC2]]
10. [[10-Provisionamento-AWS-Console-CLI-SDK]]
11. [[11-Demo-Lancando-Instancia-EC2]]
12. [[12-Precificacao-EC2]]
13. [[13-Escalabilidade-EC2-Auto-Scaling]]
14. [[14-Elastic-Load-Balancing-ELB]]
15. [[15-Mensageria-e-Filas-SQS-SNS]]
16. [[16-Simulado-Modulo-2]] (8 oficiais + 4 simuladas)
