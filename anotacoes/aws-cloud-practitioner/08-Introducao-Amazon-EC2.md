---
tags: [aws, modulo-2, ec2, compute, multi-tenancy]
---

# 08. Introdução ao Amazon EC2

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Conceitos-Chave
- **Amazon EC2 (Elastic Compute Cloud):** servidores virtuais sob demanda na nuvem — elimina compra e manutenção de hardware físico.
- **Multi-tenancy:** várias máquinas virtuais (instâncias EC2) de diferentes clientes compartilham o mesmo hardware físico (host), mas ficam **totalmente isoladas** pelo *hypervisor* gerenciado pela AWS.
- **Ciclo de vida:** você pode iniciar, parar (*stop*) ou encerrar (*terminate*) instâncias em minutos e pagar apenas pelo tempo em que estão rodando.

```mermaid
flowchart LR
    Host["Hardware Físico AWS"] --> Hyp["Hypervisor (Isolamento)"]
    Hyp --> VM1["EC2 Instância A (Cliente 1)"]
    Hyp --> VM2["EC2 Instância B (Cliente 2)"]
```

## Pegadinha de Prova
- *Multi-tenancy* **não** significa que clientes veem dados uns dos outros: o hypervisor garante isolamento completo entre VMs no mesmo host.

## Ponte 110% (Projeto 01 + Entrevista EN)
- **Projeto 01 (API SaaS):** hospedar a API FastAPI + Docker Compose em uma instância EC2 (Free Tier `t2.micro`/`t3.micro`).
- **Entrevista EN:** *"How does multi-tenancy work on EC2?"* → *"Multiple customer VMs share underlying physical hardware, while the AWS-managed hypervisor enforces strict isolation between them."*
