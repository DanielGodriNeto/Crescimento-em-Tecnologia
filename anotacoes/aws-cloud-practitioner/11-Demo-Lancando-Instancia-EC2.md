---
tags: [aws, modulo-2, ec2, demo, ami]
---

# 11. Demo: Lançando uma Instância Amazon EC2

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Configurações Essenciais ao Lançar uma EC2
1. **Name & Tags:** identificação e organização de custos.
2. **AMI (Amazon Machine Image):** template que define o OS, software e configurações iniciais da instância (fundamental para [[13-Escalabilidade-EC2-Auto-Scaling]]).
3. **Instance Type:** família e tamanho ([[09-Tipos-de-Instancias-EC2]]).
4. **Key Pair:** par de chaves criptográficas para login seguro (SSH no Linux).
5. **Network & Security Group:** firewall virtual controlando portas de entrada/saída (ex.: SSH 22, HTTP 80, HTTPS 443).
6. **Storage (EBS):** volume de disco anexado à instância.
7. **User Data (opcional):** script executado automaticamente no primeiro boot.

## Pegadinha de Prova
- A **AMI** garante que novas instâncias subam com a **mesma configuração de software**, essencial para escalar com consistência.

## Ponte 110% (Projeto 01 & Projeto 05)
- Use **Security Groups** restritivos (porta 22 só para seu IP, 80/443 abertas para o Nginx/ALB) e **User Data** para instalar Docker automaticamente no boot.
