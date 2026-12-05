---
tags: [aws, modulo-3, containers, ecr, ecs, eks, fargate]
---

# 19. Containers e Orquestração na AWS (ECR, ECS, EKS e Fargate)

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Por Que Usar Containers?
- Empacotam **aplicação + runtime + dependências** juntos, garantindo execução **idêntica** em desenvolvimento, staging e produção (elimina o *"funciona na minha máquina"*).

## Os 4 Serviços de Containers na AWS
| Serviço | Papel | Quando escolher |
|---|---|---|
| **Amazon ECR** (*Elastic Container Registry*) | Repositório seguro para armazenar imagens de container | Sempre que precisar guardar/versionar imagens Docker na AWS |
| **Amazon ECS** (*Elastic Container Service*) | Orquestrador nativo AWS (escala, health checks, ciclo de vida) | Quer orquestração integrada à AWS sem complexidade extra |
| **Amazon EKS** (*Elastic Kubernetes Service*) | Orquestração gerenciada de **Kubernetes** | Já usa ou precisa do ecossistema Kubernetes |
| **AWS Fargate** | Motor de computação **serverless** para containers (ECS/EKS) | Quer rodar containers **sem gerenciar servidores EC2** |

```mermaid
flowchart LR
    Img["Docker Image"] --> ECR["Amazon ECR (Registro)"]
    ECR --> Orch["Orquestrador: ECS ou EKS (Kubernetes)"]
    Orch --> Compute["Compute: AWS Fargate (Serverless) ou EC2"]
```

## Pegadinha de Prova
- **Trio clássico de prova (Containers + Kubernetes + Sem gerenciar servidores):** **Amazon ECR** (guardar imagem) + **Amazon EKS** (Kubernetes) + **AWS Fargate** (rodar sem servidores).

## Ponte 110% (Projeto 05 — Lab Kubernetes)
- No **Projeto 05** (`05-lab-infra-k8s-sec-suporte.md`), o lab local com `kind`/`k3s` ensina exatamente os manifestos Kubernetes que depois rodam no **Amazon EKS** em produção.
