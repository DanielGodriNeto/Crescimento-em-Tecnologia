---
tags: [aws, modulo-1, use-case, ecommerce]
---

# 06. Cloud no Mundo Real — Expansão de E-commerce Global

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Cenário
Uma empresa de e-commerce sediada em Seattle (EUA) quer expandir para clientes na Europa e na Ásia sem investir pesado em data centers próprios.

## Como os Conceitos Trabalham Juntos
1. **[[04-Infraestrutura-Global-AWS]] (Latência + Resiliência):**
   - Quanto mais longe a infraestrutura está do usuário, maior a **latência**.
   - Solução: hospedar em Regions próximas aos clientes — ex.: `eu-west-1` (Irlanda) e `ap-southeast-1` (Singapura).
   - Usar **pelo menos 2 Availability Zones (AZs)** com a mesma configuração para failover automático (High Availability + Fault Tolerance).
2. **[[03-Seis-Beneficios-da-Nuvem-AWS]] (Custo + Escala):**
   - Sem capital inicial alto, nivelando o jogo para startups e times pequenos alcançarem audiência global.
3. **[[05-Modelo-de-Responsabilidade-Compartilhada]] (Segurança + Compliance):**
   - A AWS cuida da segurança física dos data centers (*OF the Cloud*).
   - O e-commerce foca em proteger dados de clientes, controlar acessos e cumprir regulações de cartão de crédito (*IN the Cloud*).
