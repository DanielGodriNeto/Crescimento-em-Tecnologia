---
tags: [aws, modulo-2, simulado, revisao]
---

# 16. Simulado — Módulo 2: Compute in the Cloud (12 Questões)

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Parte A — Questões Oficiais do Assessment (8 Questões)

### Q1. Savings Plans + Spot Instances ([[12-Precificacao-EC2]])
Como otimizar custos para workloads críticos + jobs que não são sensíveis a tempo?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> Usar <b>Savings Plans</b> para workloads críticos (capacidade consistente e preço previsível) e <b>Spot Instances</b> para jobs não sensíveis a tempo que toleram interrupções.
</details>

### Q2. Novo App com Tráfego Incerto ([[12-Precificacao-EC2]])
Agência cria novo app web sem saber o tráfego dos primeiros meses e sem querer compromisso longo. Qual opção?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>On-Demand</b> (flexibilidade total sem compromisso de longo prazo).
</details>

### Q3. Workloads Previsíveis por 3 Anos ([[12-Precificacao-EC2]])
Indústria tem workloads previsíveis pelos próximos 3 anos e quer otimizar custos. Qual opção?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>Reserved Instances</b> (até 75% de desconto com compromisso de 1 ou 3 anos para cargas estáveis).
</details>

### Q4. Papel da AMI no Scaling ([[11-Demo-Lancando-Instancia-EC2]], [[13-Escalabilidade-EC2-Auto-Scaling]])
Qual é o papel principal de uma Amazon Machine Image (AMI) ao escalar aplicações?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> Fornecer uma <b>imagem consistente</b> para lançar novas instâncias EC2 com a mesma configuração de software.
</details>

### Q5. Como Funciona o EC2 Auto Scaling ([[13-Escalabilidade-EC2-Auto-Scaling]])
Como o Amazon EC2 Auto Scaling opera na AWS?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> Adiciona ou remove instâncias EC2 <b>automaticamente</b> com base em dados de performance e métricas da aplicação.
</details>

### Q6. EC2 Auto Scaling + ELB Juntos ([[14-Elastic-Load-Balancing-ELB]])
Como o EC2 Auto Scaling e o Elastic Load Balancing (ELB) trabalham juntos?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> O <b>EC2 Auto Scaling</b> ajusta o número de instâncias, enquanto o <b>ELB</b> distribui o tráfego de entrada uniformemente entre elas.
</details>

### Q7. Falha em Arquitetura Loosely Coupled ([[15-Mensageria-e-Filas-SQS-SNS]])
O que acontece se um componente falhar em uma arquitetura *loosely coupled*?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> O sistema <b>continua funcionando</b>, pois os outros componentes são independentes.
</details>

### Q8. Notificação Imediata de Bugs para Múltiplos Destinatários ([[15-Mensageria-e-Filas-SQS-SNS]])
Empresa precisa notificar parte da engenharia imediatamente quando um bug é reportado, enquanto outros processam depois. Qual serviço?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>Amazon SNS</b> (entrega notificações em tempo real para múltiplos destinatários simultaneamente via Pub/Sub).
</details>

---

## Parte B — Questões Simuladas Inéditas (Baseadas no Transcrito)

### S1. Multi-tenancy no EC2 ([[08-Introducao-Amazon-EC2]])
O que significa *multi-tenancy* no contexto do Amazon EC2?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> Cada VM é <b>isolada</b> (pelo hypervisor), mas compartilha recursos de uma mesma máquina física (host).
</details>

### S2. Analytics com Alto Throughput de Disco Local ([[09-Tipos-de-Instancias-EC2]])
Uma varejista precisa analisar dados históricos armazenados localmente com alto throughput de disco. Qual família EC2?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>Storage Optimized</b>.
</details>

### S3. Vantagem Principal da AWS CLI sobre o Console ([[10-Provisionamento-AWS-Console-CLI-SDK]])
Por que usar a AWS CLI em vez do Management Console para tarefas repetitivas?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> Permite <b>automação e scripting</b>, reduzindo passos manuais e erros humanos.
</details>

### S4. Diferença entre Scalability e Elasticity ([[13-Escalabilidade-EC2-Auto-Scaling]])
Qual a diferença prática entre escalabilidade e elasticidade na nuvem?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> Escalabilidade é crescer com a demanda; <b>elasticidade</b> é crescer <b>e encolher automaticamente</b> conforme a demanda oscila.
</details>
