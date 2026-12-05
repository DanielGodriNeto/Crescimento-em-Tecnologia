---
tags: [aws, modulo-2, elb, load-balancing, high-availability]
---

# 14. Direcionando Tráfego com Elastic Load Balancing (ELB)

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## O Problema & A Solução
- Sem balanceador, se o [[13-Escalabilidade-EC2-Auto-Scaling]] subir 5 instâncias EC2, o cliente não sabe para qual IP enviar a requisição.
- **Elastic Load Balancing (ELB):** serviço gerenciado que atua como **ponto único de entrada** e distribui o tráfego de entrada uniformemente entre múltiplas instâncias EC2 saudáveis (inclusive em múltiplas AZs — [[04-Infraestrutura-Global-AWS]]).

## Como ELB + Auto Scaling Trabalham Juntos
- **EC2 Auto Scaling** ajusta **quantas** instâncias existem.
- **ELB** distribui **o tráfego** igualmente entre elas (e para de enviar tráfego para instâncias que falham no *health check*).

```mermaid
flowchart LR
    Users["Usuários"] --> ELB["Elastic Load Balancing (ELB)"]
    ELB --> A["EC2 (AZ-1a)"]
    ELB --> B["EC2 (AZ-1b)"]
    ASG["EC2 Auto Scaling"] -.->|"adiciona / remove"| A & B
```

## Pegadinha de Prova
- **Não inverta os papéis:** Auto Scaling **não** roteia tráfego; ELB **não** cria nem destrói instâncias EC2.
