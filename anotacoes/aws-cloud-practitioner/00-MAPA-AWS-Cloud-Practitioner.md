---
tags: [aws, cloud-practitioner, moc, mapa]
curso: AWS Cloud Practitioner Essentials
progresso: 39% (Módulos 1, 2 e 3 concluídos)
---

# Mapa do Curso — AWS Cloud Practitioner Essentials

> **Escopo atual:** **Módulo 1 (Intro to Cloud)** + **Módulo 2 (Compute EC2)** + **Módulo 3 (Serverless, Containers & Compute)** concluídos.
> **Extras 110%:** [[CHEATSHEET-AWS-Cloud-Practitioner]] · `anki-aws-cloud-practitioner.csv` · `mapa-interativo.html` · Learn Harness SRS sincronizado.

## Grafo Global de Conceitos (Módulos 1, 2 & 3)

```mermaid
flowchart TD
    M1["Módulo 1: Intro to Cloud"] --> INFRA["04. Infraestrutura Global"]
    M1 --> SRM["05. Shared Responsibility"]

    M2["Módulo 2: Compute EC2"] --> EC2["08–12. EC2, CLI/SDK, Preços"]
    M2 --> ASG["13–14. Auto Scaling + ELB"]
    M2 --> MSG["15. SQS & SNS"]

    M3["Módulo 3: Compute Services"] --> SL["17–18. Serverless & AWS Lambda"]
    M3 --> CT["19. ECR + ECS/EKS + Fargate"]
    M3 --> ADD["20. Beanstalk, Batch, Lightsail"]

    SRM --> SL
    INFRA --> ASG
    MSG --> SL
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

## Módulo 3 — Exploring Compute Services
17. [[17-Introducao-Serverless-Computing]]
18. [[18-AWS-Lambda]]
19. [[19-Containers-Orquestracao-ECR-ECS-EKS-Fargate]]
20. [[20-Servicos-Adicionais-Beanstalk-Batch-Lightsail]]
21. [[21-Simulado-Modulo-3]] (8 oficiais + 4 simuladas)
