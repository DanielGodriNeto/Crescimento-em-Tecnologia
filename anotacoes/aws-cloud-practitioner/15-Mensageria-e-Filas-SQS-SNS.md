---
tags: [aws, modulo-2, sqs, sns, microservices, decoupled]
---

# 15. Mensageria e Filas: Amazon SQS e Amazon SNS

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Arquitetura Monolítica vs. Microsserviços (Loosely Coupled)
- **Tightly Coupled (Monolito):** componentes fortemente dependentes — se 1 componente falha, **o sistema inteiro cai**.
- **Loosely Coupled (Microsserviços):** componentes independentes — se 1 componente falha, **o restante continua operando normalmente**.

## Amazon SQS vs. Amazon SNS
| Serviço | Modelo | Como funciona | Quando usar |
|---|---|---|---|
| **Amazon SQS** (*Simple Queue Service*) | **Fila (Pull / Queue)** | Armazena mensagens até um consumidor processar e deletar; desacopla produtor e consumidor | Processamento assíncrono em background, absorver picos de pedidos sem perder mensagens |
| **Amazon SNS** (*Simple Notification Service*) | **Pub/Sub (Push / Topic)** | Publica em um tópico e entrega **em tempo real** para múltiplos assinantes simultâneos (e-mail, SMS, HTTP, SQS, Lambda) | Notificações imediatas para vários times/sistemas ao mesmo tempo (ex.: alerta de bug crítico) |

```mermaid
flowchart LR
    P["Produtor"] --> SQS["Amazon SQS (Fila)"] --> W["Worker (processa depois)"]
    P2["Sistema de Bugs"] --> SNS["Amazon SNS (Tópico)"]
    SNS --> E1["Time A (Imediato)"]
    SNS --> E2["Time B (Imediato)"]
    SNS --> Q2["Fila SQS (Depois)"]
```

## Ponte 110% (Projeto 01)
- No **Projeto 01 (API SaaS)**, o conceito de fila assíncrona (Redis/RQ ou SQS) desacopla a API rápida dos workers lentos de webhook.
