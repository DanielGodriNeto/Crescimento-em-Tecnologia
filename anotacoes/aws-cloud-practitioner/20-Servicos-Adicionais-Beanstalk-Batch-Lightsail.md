---
tags: [aws, modulo-3, elastic-beanstalk, batch, lightsail]
---

# 20. Serviços Adicionais de Compute (Elastic Beanstalk, Batch e Lightsail)

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Comparativo Rápido
| Serviço | Foco | Melhor Caso de Uso |
|---|---|---|
| **AWS Elastic Beanstalk** | PaaS — você sobe o código e a AWS provisiona EC2, ELB e Auto Scaling automaticamente | Devs que querem deploy rápido de web apps sem configurar toda a infra na mão |
| **AWS Batch** | Processamento em lote paralelo em larga escala | Milhares de simulações científicas (ex.: *protein folding*) agendadas e escaladas automaticamente sem interação em tempo real |
| **Amazon Lightsail** | Pacote simples (compute + storage + rede) com preço mensal previsível | Blogs, sites pequenos e projetos simples com pouco tráfego |

```mermaid
flowchart TD
    Q{"Qual o workload?"}
    Q -->|"Web app rápido (PaaS)"| EB["AWS Elastic Beanstalk"]
    Q -->|"Milhares de jobs paralelos"| B["AWS Batch"]
    Q -->|"Blog / site simples previsível"| LS["Amazon Lightsail"]
```

## Pegadinha de Prova
- **Simulações paralelas em massa** (ex.: *protein folding*) = **AWS Batch** (não Lambda!).
- **Blog / site pequeno com preço previsível** = **Amazon Lightsail** (não Fargate/EKS!).

## Ponte 110% (Entrevista EN)
- **Entrevista EN:** *"When would you pick AWS Batch over AWS Lambda?"* → *"When running thousands of compute-heavy, parallel batch jobs that need automated job queuing and scaling beyond Lambda's short-lived execution model."*
