---
tags: [aws, modulo-1, security, shared-responsibility]
---

# 05. Modelo de Responsabilidade Compartilhada AWS

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Regra de Ouro (Analogia da Casa)
- **AWS = Security OF the Cloud** (construtora garante paredes fortes e portas sólidas).
- **Cliente = Security IN the Cloud** (dono da casa fecha e tranca a porta).

## Divisão de Responsabilidades
| Responsabilidade da AWS (*OF the Cloud*) | Responsabilidade do Cliente (*IN the Cloud*) |
|---|---|
| Segurança física dos data centers (portas, vigilância, controle de acesso) | **Sistema Operacional (OS):** patches de segurança, contas de usuário, chaves de login (AWS não tem backdoor) |
| Manutenção de hardware físico | **Aplicações:** código, configurações seguras e compliance |
| Camada de rede física e camada de virtualização (*hypervisor*) | **Dados:** quais dados armazenar, quem tem acesso (conceder/revogar) e **criptografia client-side** |
| Atualização do software base de computação, rede, armazenamento e banco gerenciado | Configurações de segurança dentro da conta AWS |

> **Nota importante:** A divisão exata pode variar conforme o serviço AWS utilizado (detalhado em módulos futuros).

## Conexões
- Aplicado em [[06-Cloud-no-Mundo-Real-Ecommerce]] (compliance de cartão de crédito).
- Cobrado nas Questões 7 e 8 de [[07-Simulado-Modulo-1]].
