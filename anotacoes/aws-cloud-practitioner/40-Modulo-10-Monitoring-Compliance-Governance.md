---
tags: [aws, modulo-10, monitoring, cloudwatch, cloudtrail, config, trusted-advisor]
---

# 40. Módulo 10 — Monitoramento, Compliance e Governança

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Os 4 Pilares de Observabilidade e Auditoria na AWS
| Serviço | Pergunta que Responde | Exemplo Prático |
|---|---|---|
| **Amazon CloudWatch** | *"Como está a performance agora?"* | Métricas (CPU, latência), logs, dashboards e **alarmes** que disparam Auto Scaling/SNS |
| **AWS CloudTrail** | *"Quem fez o quê, quando e de onde?"* | Auditoria de **todas as chamadas de API** na conta AWS |
| **AWS Config** | *"Como a configuração mudou ao longo do tempo?"* | Histórico de configurações e verificação contínua de regras de compliance |
| **AWS Trusted Advisor** | *"Como melhorar minha conta seguindo boas práticas?"* | Recomendações em 5 áreas: Custo, Performance, Segurança, Tolerância a Falhas e Limites |

```mermaid
flowchart LR
    Res["Recursos AWS"] --> CW["CloudWatch (Métricas + Alarmes)"]
    API["Chamadas de API"] --> CT["CloudTrail (Auditoria: Quem fez)"]
    Cfg["Mudanças de Config"] --> CFG["AWS Config (Compliance Histórico)"]
    Acct["Conta AWS"] --> TA["Trusted Advisor (Boas Práticas)"]
```

## Pegadinha de Prova
- **Não confunda:** **CloudWatch** = métricas/performance; **CloudTrail** = auditoria de chamadas de API (*quem deletou o bucket?*).
