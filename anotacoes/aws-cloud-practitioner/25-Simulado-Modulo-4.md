---
tags: [aws, modulo-4, simulado, revisao]
---

# 25. Simulado — Módulo 4: Going Global (9 Questões)

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Parte A — Questões Oficiais do Assessment (6 Questões)

### Q1. Os 4 Fatores para Escolher uma AWS Region ([[22-Intro-Going-Global-e-Escolha-Regions]])
Quais 4 fatores uma organização deve considerar ao escolher uma AWS Region?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>Compliance, proximity to customers, feature availability e pricing</b>.
</details>

### Q2. Benefícios de Múltiplas Regions e Múltiplas AZs — Selecione 2 ([[22-Intro-Going-Global-e-Escolha-Regions]])
Quais os 2 principais benefícios de usar múltiplas AWS Regions e múltiplas AZs?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>Low latency for end users</b> e <b>High availability and fault tolerance</b>.
</details>

### Q3. Propósito das AWS Edge Locations ([[23-Edge-Locations-CloudFront-e-Infra-Global]])
Qual opção melhor descreve o propósito e benefício das Edge Locations?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>Fazem cache de conteúdo</b> para entregar dados com menor latência e maior velocidade de transferência aos usuários finais.
</details>

### Q4. Relação entre Regions, AZs e Edge Locations ([[23-Edge-Locations-CloudFront-e-Infra-Global]])
Como Regions, AZs e Edge Locations se relacionam?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> AWS Regions são locais físicos com múltiplas AZs. <b>Edge locations ficam fora das AWS Regions</b> e fazem cache de conteúdo frequentemente acessado.
</details>

### Q5. Benefícios do AWS CloudFormation ([[24-Infraestrutura-como-Codigo-CloudFormation]])
O que o AWS CloudFormation permite fazer?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> Modelar e provisionar recursos AWS <b>usando código (IaC)</b> para automatizar o gerenciamento, reduzir erros e manter consistência entre ambientes.
</details>

### Q6. Deploy Repetível e Consistente Multi-Region ([[24-Infraestrutura-como-Codigo-CloudFormation]])
Empresa biomédica quer implantar web + banco + fila em múltiplas Regions com automação e consistência. Qual abordagem?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> Usar um serviço de <b>Infrastructure as Code (IaC) como o AWS CloudFormation</b>.
</details>

---

## Parte B — Questões Simuladas Inéditas (3 Questões)

### S1. Lei de Soberania de Dados ([[22-Intro-Going-Global-e-Escolha-Regions]])
Uma fintech brasileira é obrigada por lei a manter dados financeiros dentro do Brasil. Qual dos 4 fatores de escolha de Region pesa primeiro?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>Compliance</b> (exige escolher <code>sa-east-1</code> em São Paulo).
</details>

### S2. Edge Location vs. Region para Cache ([[23-Edge-Locations-CloudFront-e-Infra-Global]])
Por que o conteúdo em cache no CloudFront chega mais rápido usando Edge Locations?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> Porque as Edge Locations ficam geograficamente mais próximas dos usuários finais (fora das Regions), reduzindo a distância de rede.
</details>

### S3. Erro Manual em Staging vs. Produção ([[24-Infraestrutura-como-Codigo-CloudFormation]])
Como evitar que o ambiente de produção tenha configurações diferentes do ambiente de staging na AWS?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> Provisionar ambos a partir do <b>mesmo template AWS CloudFormation (IaC)</b>.
</details>
