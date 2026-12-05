---
tags: [aws, modulo-3, simulado, revisao]
---

# 21. Simulado — Módulo 3: Exploring Compute Services (12 Questões)

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Parte A — Questões Oficiais do Assessment (8 Questões)

### Q1. Responsabilidade do Cliente no Serverless ([[17-Introducao-Serverless-Computing]])
O que o cliente é responsável por gerenciar em um serviço serverless como o AWS Lambda?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>O código da aplicação</b> (a AWS gerencia infraestrutura, OS, escala e disponibilidade).
</details>

### Q2. Modelo Ideal para Focar Apenas em Código ([[17-Introducao-Serverless-Computing]])
Desenvolvedor lança novo microsserviço e quer focar só em escrever e implantar código, sem gerenciar servidores ou escala. Qual modelo?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>Serverless</b>.
</details>

### Q3. Melhor Cenário para AWS Lambda ([[18-AWS-Lambda]])
Qual cenário é o melhor encaixe para AWS Lambda?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>Processar imagens automaticamente</b> assim que usuários fazem upload em um bucket Amazon S3 (event-driven).
</details>

### Q4. Trio: Imagem + Kubernetes + Sem Servidores ([[19-Containers-Orquestracao-ECR-ECS-EKS-Fargate]])
Empresa tem imagem de container, quer guardar com segurança, orquestrar com Kubernetes e não gerenciar servidores. Qual combinação?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>Amazon ECR + Amazon EKS + AWS Fargate</b>.
</details>

### Q5. Escalar e Monitorar Containers do ECR ([[19-Containers-Orquestracao-ECR-ECS-EKS-Fargate]])
Imagem já está no Amazon ECR; time precisa iniciar/parar containers por tráfego e monitorar saúde. Qual serviço?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> Um serviço de orquestração como <b>Amazon ECS ou Amazon EKS</b>.
</details>

### Q6. Consistência Entre Dev, Staging e Produção ([[19-Containers-Orquestracao-ECR-ECS-EKS-Fargate]])
App funciona local mas falha em staging. Como garantir execução consistente em todos os ambientes?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>Empacotar a aplicação em um container</b> incluindo todas as dependências e runtime.
</details>

### Q7. Milhares de Simulações Paralelas ([[20-Servicos-Adicionais-Beanstalk-Batch-Lightsail]])
Farmacêutica precisa rodar milhares de simulações paralelas de *protein folding* sem interação em tempo real. Qual serviço?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>AWS Batch</b>.
</details>

### Q8. Blog Simples com Preço Previsível ([[20-Servicos-Adicionais-Beanstalk-Batch-Lightsail]])
Freelancer cria blog com tráfego mínimo querendo compute + storage num pacote simples e econômico. Qual serviço?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>Amazon Lightsail</b>.
</details>
