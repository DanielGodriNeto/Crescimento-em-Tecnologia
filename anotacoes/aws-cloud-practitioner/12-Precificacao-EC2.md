---
tags: [aws, modulo-2, ec2, pricing, finops]
---

# 12. Precificação do Amazon EC2

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Os 5 Modelos de Preço EC2
| Modelo | Desconto / Compromisso | Melhor Caso de Uso |
|---|---|---|
| **On-Demand** | Sem compromisso; paga por segundo/hora | Apps novos, tráfego imprevisível, testes iniciais |
| **Savings Plans** | Até ~72% (compromisso de gasto $/hora por 1 ou 3 anos) | Workloads críticos com uso consistente e flexibilidade entre instâncias/serviços |
| **Reserved Instances (RI)** | Até **75%** (compromisso de 1 ou 3 anos) | Workloads estáveis e previsíveis por longo prazo |
| **Spot Instances** | Até **90%** (pode ser interrompida pela AWS com aviso de 2 min) | Jobs tolerantes a falhas/interrupção e sem urgência (batch, render, testes) |
| **Dedicated Hosts** | Servidor físico exclusivo seu | Requisitos rígidos de licenciamento (BYOL) ou compliance |

## Pegadinha de Prova
- **Combinação clássica de prova:** **Savings Plans** para workloads críticos contínuos + **Spot Instances** para jobs não sensíveis a tempo.
- **Tráfego incerto no início:** sempre **On-Demand** (nunca Reserved/Savings antes de conhecer o padrão).

## Ponte 110% (Entrevista EN)
- *"How would you optimize EC2 costs for a mix of steady APIs and nightly batch jobs?"* → *"Use Savings Plans or Reserved Instances for the steady baseline APIs, and Spot Instances for fault-tolerant nightly batch jobs."*
