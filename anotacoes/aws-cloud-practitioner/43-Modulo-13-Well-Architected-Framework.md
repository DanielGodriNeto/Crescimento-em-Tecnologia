---
tags: [aws, modulo-13, well-architected, architecture]
---

# 43. Módulo 13 — AWS Well-Architected Framework (Os 6 Pilares)

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Os 6 Pilares do AWS Well-Architected Framework
1. **Operational Excellence (Excelência Operacional):** rodar e monitorar sistemas entregando valor contínuo (automação, IaC, mudanças pequenas e reversíveis).
2. **Security (Segurança):** proteger dados, sistemas e ativos (IAM least privilege, rastreabilidade, criptografia, defesa em profundidade).
3. **Reliability (Confiabilidade):** recuperar-se automaticamente de falhas e atender à demanda (multi-AZ, backups testados, escala horizontal).
4. **Performance Efficiency (Eficiência de Performance):** usar recursos de TI de forma eficiente e evoluir com novas tecnologias (escolher o tipo certo de EC2/banco, serverless).
5. **Cost Optimization (Otimização de Custos):** entregar valor de negócio pelo menor preço (pay-as-you-go, rightsizing, Savings Plans/Spot, eliminar ociosos).
6. **Sustainability (Sustentabilidade):** minimizar o impacto ambiental dos workloads na nuvem (eficiência energética, regiões verdes, otimizar utilização).

```mermaid
flowchart TD
    WA["AWS Well-Architected Framework"] --> P1["1. Operational Excellence"]
    WA --> P2["2. Security"]
    WA --> P3["3. Reliability"]
    WA --> P4["4. Performance Efficiency"]
    WA --> P5["5. Cost Optimization"]
    WA --> P6["6. Sustainability"]
```

## Pegadinha de Prova
- Lembre dos **6 pilares exatos** — questões de prova frequentemente pedem para identificar qual pilar corresponde a *recuperação de falhas* (**Reliability**) vs. *eliminar recursos ociosos* (**Cost Optimization**) vs. *impacto ambiental* (**Sustainability**).
