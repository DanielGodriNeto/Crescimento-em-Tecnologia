---
tags: [aws, cloud-practitioner, moc, mapa]
curso: AWS Cloud Practitioner Essentials
progresso: 13% (Módulo 1 concluído)
---

# Mapa do Curso — AWS Cloud Practitioner Essentials

> **Escopo atual:** Apenas conteúdo capturado do **Módulo 1: Introduction to the Cloud** (6 lições + 8 questões de Assessment).

## Grafo de Conceitos (Módulo 1)

```mermaid
flowchart TD
    M1["Módulo 1: Introduction to the Cloud"] --> CS["01. Cliente-Servidor & Pay-as-you-go"]
    M1 --> DEF["02. Definição de Cloud & Modelos de Deploy"]
    M1 --> BEN["03. 6 Benefícios da Nuvem AWS"]
    M1 --> INFRA["04. Infraestrutura Global AWS"]
    M1 --> SRM["05. Responsabilidade Compartilhada"]
    M1 --> REAL["06. Caso Real: E-commerce Global"]
    M1 --> QUIZ["07. Simulado Módulo 1 (8 questões)"]

    CS -->|"paga só pelo uso"| BEN
    DEF -->|"Cloud / On-Prem / Hybrid"| BEN
    BEN -->|"Go Global in Minutes"| INFRA
    INFRA -->|"Regions → 3+ AZs → Data Centers"| REAL
    SRM -->|"Security OF vs IN the Cloud"| REAL
    REAL -.->|"validação"| QUIZ
```

## Notas do Módulo 1 (Obsidian `[[wikilinks]]`)
1. [[01-Modelo-Cliente-Servidor-e-Pay-As-You-Go]] — Analogia da cafeteria, requisições/respostas e pagar só pelo que usa.
2. [[02-Definicao-Cloud-e-Modelos-de-Deploy]] — História da AWS (SQS 2004, S3/EC2 2006), definição oficial e Cloud vs. On-Premises vs. Hybrid.
3. [[03-Seis-Beneficios-da-Nuvem-AWS]] — Os 6 benefícios clássicos de negócio e escala na AWS.
4. [[04-Infraestrutura-Global-AWS]] — Regions, Availability Zones (AZs), Data Centers, High Availability e Fault Tolerance.
5. [[05-Modelo-de-Responsabilidade-Compartilhada]] — *Security OF the Cloud* (AWS) vs. *Security IN the Cloud* (Cliente).
6. [[06-Cloud-no-Mundo-Real-Ecommerce]] — Como Infraestrutura Global + Responsabilidade Compartilhada atuam juntas num e-commerce global.
7. [[07-Simulado-Modulo-1]] — Simulado completo com as 8 questões oficiais do Assessment + gabarito comentado.
