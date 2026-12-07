---
tags: [aws, modulo-9, security, iam, kms, shield, waf, guardduty]
---

# 39. Módulo 9 — Segurança na AWS (IAM, Organizations, KMS, Shield, WAF e GuardDuty)

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Identidade, Acesso & Governança Multi-Conta
- **AWS IAM (Identity and Access Management):** gerencia usuários, grupos, políticas (JSON) e **IAM Roles** (credenciais temporárias).
  - **Boas práticas obrigatórias:** **Princípio do Menor Privilégio (Least Privilege)**, **MFA** na conta root e usuários, e **nunca** usar o root user no dia a dia.
- **AWS Organizations:** gerencia múltiplas contas AWS centralmente com **OUs (Organizational Units)** e **SCPs (Service Control Policies)** para restringir o máximo de permissões permitidas.

## Proteção de Dados e Ameaças
| Serviço | Função |
|---|---|
| **AWS KMS** (*Key Management Service*) | Criar e gerenciar chaves criptográficas (criptografia em repouso/trânsito) |
| **AWS Shield** | Proteção contra ataques **DDoS** (Standard gratuito automático; Advanced com suporte 24/7) |
| **AWS WAF** (*Web Application Firewall*) | Filtra tráfego HTTP/HTTPS contra **SQL Injection, XSS** e bots |
| **Amazon GuardDuty** | Detecção inteligente de ameaças analisando logs continuamente |
| **Amazon Inspector** | Avalia vulnerabilidades automatizadas em EC2, ECR e Lambda |
| **AWS Artifact** | Portal sob demanda para baixar **relatórios de compliance** (ISO, SOC, PCI) |

```mermaid
flowchart LR
    U["Usuário / App"] -->|"Least Privilege + MFA"| IAM["AWS IAM"]
    Web["Tráfego Web"] --> Shield["AWS Shield (DDoS)"] --> WAF["AWS WAF (SQLi/XSS)"] --> App["App AWS"]
    Logs["Logs da Conta"] --> GD["Amazon GuardDuty (Ameaças)"]
```

## Pegadinha de Prova
- **DDoS** = **AWS Shield** | **SQL Injection / XSS** = **AWS WAF** | **Detecção de ameaças** = **GuardDuty** | **Relatórios de auditoria/compliance** = **AWS Artifact**.
