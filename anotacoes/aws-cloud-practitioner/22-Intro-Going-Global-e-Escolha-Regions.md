---
tags: [aws, modulo-4, regions, compliance, latency]
---

# 22. Going Global e os 4 Fatores para Escolher uma AWS Region

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Os 4 Fatores de Escolha de uma AWS Region
1. **Compliance (Conformidade / Governança de Dados):** leis locais podem exigir que os dados nunca saiam de determinado país/região.
2. **Proximity to Customers (Proximidade / Latência):** escolher uma Region próxima aos usuários finais reduz a latência.
3. **Feature / Service Availability (Disponibilidade de Serviços):** nem toda Region tem todos os serviços AWS recém-lançados.
4. **Pricing (Preço):** os custos de serviços variam de uma Region para outra (impostos, energia, infraestrutura local).

```mermaid
flowchart LR
    R["Escolha de AWS Region"] --> C["1. Compliance"]
    R --> P["2. Proximidade (Latência)"]
    R --> F["3. Serviços Disponíveis"]
    R --> PR["4. Preço"]
```

## Pegadinha de Prova
- **Benefícios de usar múltiplas Regions + múltiplas AZs:** **Low latency** para usuários finais + **High availability & Fault tolerance**.

## Ponte 110% (Entrevista EN)
- *"How do you decide which AWS Region to deploy a new workload to?"* → *"Based on four factors: regulatory compliance, proximity/latency to users, service availability, and regional pricing."*
