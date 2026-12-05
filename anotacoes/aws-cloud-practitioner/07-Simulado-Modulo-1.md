---
tags: [aws, modulo-1, simulado, revisao]
---

# 07. Simulado — Módulo 1 (8 Questões Oficiais)

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

### Q1. Modelo Cliente-Servidor e Cloud Computing ([[01-Modelo-Cliente-Servidor-e-Pay-As-You-Go]])
Qual afirmação melhor descreve o modelo cliente-servidor e sua relação com a nuvem?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> O cliente envia requisições ao servidor, que processa e devolve respostas. A computação em nuvem fornece recursos de servidor escaláveis acessíveis pela internet.
</details>

### Q2. Definição de Cloud e Custo Fixo ([[02-Definicao-Cloud-e-Modelos-de-Deploy]])
Um gerente financeiro teme custos fixos ao migrar para a nuvem. Como responder?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> Cloud computing entrega recursos de TI pela internet no modelo <b>pay-as-you-go</b>, reduzindo custos fixos e trazendo orçamento flexível.
</details>

### Q3. Modelo de Deploy para Governo ([[02-Definicao-Cloud-e-Modelos-de-Deploy]])
Uma agência governamental quer manter controle total de parte da infra local, mas usar AWS para apps específicos. Qual modelo?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>Hybrid</b> (combina sistemas on-premises com serviços em nuvem).
</details>

### Q4. Reduzir Overhead de Infra Física ([[03-Seis-Beneficios-da-Nuvem-AWS]])
Uma grande empresa quer reduzir o overhead operacional de gerenciar sua própria infraestrutura física. Qual benefício?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>Stop spending money running and maintaining data centers</b>.
</details>

### Q5. Diferença entre Region e Availability Zone ([[04-Infraestrutura-Global-AWS]])
Como explicar a diferença entre AWS Region e Availability Zone?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> Uma <b>Region</b> é uma localização geográfica com <b>3 ou mais AZs</b>. Uma <b>Availability Zone</b> é uma localização distinta dentro da Region com <b>1 ou mais data centers discretos</b> (energia, rede e conectividade independentes).
</details>

### Q6. Benefícios da Infraestrutura Global — Selecione 2 ([[04-Infraestrutura-Global-AWS]])
Quais dois benefícios da Infraestrutura Global AWS garantem performance e confiabilidade para um app web global?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>High availability</b> e <b>Fault tolerance</b>.
</details>

### Q7. Segurança Física na Nuvem ([[05-Modelo-de-Responsabilidade-Compartilhada]])
Uma empresa financeira teme não ter equipe para proteger o data center físico na nuvem. De quem é essa responsabilidade?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> A <b>AWS</b> é responsável pela segurança física da infraestrutura; a empresa foca em proteger seus dados e aplicações <b>dentro</b> da nuvem.
</details>

### Q8. Responsabilidades do Cliente — Selecione 2 ([[05-Modelo-de-Responsabilidade-Compartilhada]])
Segundo o Shared Responsibility Model, quais duas tarefas são responsabilidade do cliente?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>Gerenciar patches do sistema operacional (OS)</b> e <b>criptografar dados client-side</b>. (Segurança física, hardware e atualização de software de serviços gerenciados são da AWS.)
</details>

---

## Parte B — Questões Simuladas Inéditas (Baseadas no Transcrito)

### S1. Analogia da Cafeteria & Desprovisionamento ([[01-Modelo-Cliente-Servidor-e-Pay-As-You-Go]])
Uma startup lança uma campanha promocional de 48 horas e provisiona 10 servidores extras na AWS. Após o evento, ela desprovisiona os 10 servidores. O que acontece com a cobrança desses recursos?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> A cobrança pelos 10 servidores para <b>imediatamente</b> após o desprovisionamento (modelo <i>pay-as-you-go</i>, sem pagar por capacidade ociosa).
</details>

### S2. Origem dos Serviços AWS ([[02-Definicao-Cloud-e-Modelos-de-Deploy]])
Qual foi o primeiro serviço público de infraestrutura lançado pela AWS em novembro de 2004, antes do S3 e do EC2?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>Amazon SQS (Simple Queue Service)</b>. Em 2006 vieram o Amazon S3 e o Amazon EC2.
</details>

### S3. Latência em Expansão Internacional ([[06-Cloud-no-Mundo-Real-Ecommerce]])
Um e-commerce de Seattle quer atender usuários na Europa e na Ásia com menor latência. Qual decisão de arquitetura na AWS resolve isso diretamente?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> Implantar a aplicação em <b>AWS Regions próximas aos clientes</b> (ex.: <code>eu-west-1</code> na Irlanda e <code>ap-southeast-1</code> em Singapura) e distribuir em pelo menos 2 AZs por Region.
</details>

### S4. Backdoor no Sistema Operacional ([[05-Modelo-de-Responsabilidade-Compartilhada]])
A AWS descobre uma vulnerabilidade crítica no sistema operacional rodando dentro de uma instância de um cliente. A AWS pode entrar no OS e aplicar o patch automaticamente?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>Não.</b> A AWS não possui backdoor nem chaves de acesso ao OS do cliente; ela pode notificar o dono da conta, mas aplicar patches no OS é 100% responsabilidade do cliente (<i>Security IN the Cloud</i>).
</details>
