---
tags: [aws, modulo-3, serverless, compute]
---

# 17. Introdução ao Serverless Computing

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Conceitos-Chave
- **Serverless Computing:** modelo em que você executa aplicações **sem provisionar nem gerenciar servidores**.
- **Responsabilidade do Cliente:** apenas o **código da aplicação** (e dados).
- **Responsabilidade da AWS:** infraestrutura física, sistema operacional, escalonamento automático e alta disponibilidade.
- **Custo:** você paga apenas quando o código executa — sem pagar por servidores ociosos.

```mermaid
flowchart LR
    Dev["Desenvolvedor"] -->|"gerencia só o código"| Code["Código da Aplicação"]
    AWS["AWS (Serverless)"] -->|"gerencia"| Infra["Servidores + OS + Escala + HA"]
```

## Pegadinha de Prova
- Serverless **não** significa *"cliente não gerencia nada"* — o cliente ainda é responsável pelo **código da aplicação** (veja [[05-Modelo-de-Responsabilidade-Compartilhada]]).

## Ponte 110% (Entrevista EN + Projetos)
- **Entrevista EN:** *"What does the customer manage in a serverless model like AWS Lambda?"* → *"Only the application code and its data; AWS handles provisioning, OS patching, scaling, and availability."*
