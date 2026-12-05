---
tags: [aws, modulo-2, auto-scaling, elasticity, scalability]
---

# 13. Escalabilidade com Amazon EC2 Auto Scaling

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Scalability vs. Elasticity
- **Scalability (Escalabilidade):** começar pequeno e crescer conforme a demanda aumenta.
- **Elasticity (Elasticidade):** crescer **e encolher automaticamente** conforme a demanda oscila, evitando pagar por capacidade ociosa.

## Como o Amazon EC2 Auto Scaling Funciona
- Adiciona (*scale out*) ou remove (*scale in*) instâncias EC2 automaticamente com base em métricas de performance (ex.: uso de CPU) ou agendamentos.
- Usa uma **AMI** ([[11-Demo-Lancando-Instancia-EC2]]) para garantir que toda nova instância seja idêntica.
- **3 limites de capacidade:**
  - **Minimum capacity:** mínimo de instâncias sempre rodando.
  - **Desired capacity:** número alvo atual.
  - **Maximum capacity:** teto máximo para evitar explosão de custos.
- **Tipos de scaling:** **Dynamic Scaling** (reage à demanda em tempo real) e **Predictive Scaling** (antecipa picos recorrentes com ML).

```mermaid
flowchart LR
    M["Métricas (CPU / Tráfego)"] --> ASG["EC2 Auto Scaling Group"]
    AMI["AMI Consistente"] --> ASG
    ASG -->|"Scale Out (+)"| EC2["Novas Instâncias EC2"]
    ASG -->|"Scale In (-)"| STOP["Remove Ociosas"]
```
