---
tags: [aws, modulo-5, simulado, revisao]
---

# 30. Simulado — Módulo 5: Networking (12 Questões)

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Parte A — Questões Oficiais do Assessment (8 Questões)

### Q1. Acesso Seguro para Força de Trabalho Remota Global ([[27-Conectividade-VPN-Direct-Connect-Client-VPN]])
Empresa precisa de serviço totalmente gerenciado com autenticação avançada para vendedores remotos globais acessarem a AWS. Qual?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>AWS Client VPN</b>.
</details>

### Q2. Conexão Dedicada com Maior Banda e Consistência ([[27-Conectividade-VPN-Direct-Connect-Client-VPN]])
Cliente quer conexão dedicada do data center on-premises para a VPC com mais largura de banda e rede consistente. Qual?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>AWS Direct Connect</b>.
</details>

### Q3. Função Principal do DNS ([[29-Global-Networking-DNS-Route53-CloudFront-Global-Accelerator]])
Qual é a função principal de um Domain Name System (DNS)?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> Traduzir nomes de domínio legíveis por humanos em endereços IP legíveis por máquinas.
</details>

### Q4. Segurança de Rede no Shared Responsibility Model ([[28-Security-Groups-vs-Network-ACLs]])
Ao criar recursos em subnets da VPC, o que é responsabilidade do cliente para proteger o tráfego de rede?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> Proteger o tráfego de rede das subnets e recursos usando <b>Network ACLs e Security Groups</b>.
</details>

### Q5. Vídeos de Treinamento e Conteúdo Estático Global ([[29-Global-Networking-DNS-Route53-CloudFront-Global-Accelerator]])
Cliente financeiro precisa entregar vídeos de treinamento e conteúdo estático mundialmente com baixa latência. Qual serviço?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>Amazon CloudFront</b> (CDN via Edge Locations).
</details>

### Q6. Registro de Domínios + Roteamento DNS (AWS e Fora) ([[29-Global-Networking-DNS-Route53-CloudFront-Global-Accelerator]])
Empresa de mídia quer gerenciar registro de domínios e rotear tráfego para recursos dentro e fora da AWS. Qual serviço?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>Amazon Route 53</b>.
</details>

### Q7. Roteamento por Saúde do Endpoint + IPs Estáticos na Rede AWS ([[29-Global-Networking-DNS-Route53-CloudFront-Global-Accelerator]])
Cliente quer melhorar disponibilidade e performance roteando tráfego por saúde do endpoint, localização do usuário e políticas. Qual serviço?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>AWS Global Accelerator</b>.
</details>

### Q8. O Que É Networking na AWS Cloud ([[26-Amazon-VPC-e-Subnets]])
Como é definido networking na AWS Cloud?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> Dispositivos e serviços interconectados que trocam dados e recursos para hospedar aplicações na nuvem.
</details>

---

## Parte B — Questões Simuladas Inéditas (4 Questões)

### S1. Security Group vs. Network ACL (Stateful/Stateless) ([[28-Security-Groups-vs-Network-ACLs]])
Você libera a porta 443 de entrada em uma instância EC2. Em qual firewall a resposta de saída é liberada automaticamente sem precisar criar regra de saída?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> No <b>Security Group</b> (pois é <b>stateful</b>; a Network ACL é <i>stateless</i>).
</details>

### S2. Bloquear um IP Específico Malicioso ([[28-Security-Groups-vs-Network-ACLs]])
Você precisa criar uma regra explícita de <b>DENY</b> para bloquear um IP específico antes que ele alcance sua subnet. Qual recurso usar?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>Network ACL (NACL)</b>, pois Security Groups suportam apenas regras <i>Allow</i>.
</details>

### S3. Acesso Público na VPC ([[26-Amazon-VPC-e-Subnets]])
Qual componente precisa ser anexado a uma VPC para que uma subnet pública consiga receber tráfego da internet?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>Internet Gateway (IGW)</b>.
</details>

### S4. CloudFront vs. Global Accelerator ([[29-Global-Networking-DNS-Route53-CloudFront-Global-Accelerator]])
Qual a diferença prática principal entre Amazon CloudFront e AWS Global Accelerator?
<details><summary>Ver resposta</summary>
<b>Resposta:</b> <b>CloudFront</b> foca em <b>cache de conteúdo</b> (estático/dinâmico/vídeos) nas Edge Locations; <b>Global Accelerator</b> foca em <b>IPs estáticos e roteamento inteligente</b> pela rede global AWS com failover por saúde do endpoint.
</details>
