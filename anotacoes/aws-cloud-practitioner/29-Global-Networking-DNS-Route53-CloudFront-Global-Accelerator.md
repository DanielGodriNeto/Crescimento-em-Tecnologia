---
tags: [aws, modulo-5, dns, route53, cloudfront, global-accelerator]
---

# 29. Redes Globais: DNS, Route 53, CloudFront e Global Accelerator

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Os 3 Pilares de Entrega e Roteamento Global
- **DNS (Domain Name System):** traduz nomes de domínio legíveis por humanos (ex.: `example.com`) para endereços IP legíveis por máquinas.
- **Amazon Route 53:** serviço DNS gerenciado da AWS — faz **registro de domínios**, **roteamento DNS** e **health checks** para recursos hospedados **na AWS ou fora dela**.
- **Amazon CloudFront:** CDN global que acelera entrega de **conteúdo estático e dinâmico** (ex.: vídeos de treinamento, imagens) com baixa latência usando **Edge Locations** ([[23-Edge-Locations-CloudFront-e-Infra-Global]]).
- **AWS Global Accelerator:** serviço de rede de borda que fornece **IPs estáticos**, direciona tráfego pela **rede global privada da AWS** e roteia para endpoints saudáveis considerando **saúde do endpoint, localização do usuário e políticas**.

```mermaid
flowchart LR
    U["Usuário Global"] --> R53["Amazon Route 53 (DNS + Domínio)"]
    U --> CF["Amazon CloudFront (Cache/Vídeos nas Edge Locations)"]
    U --> GA["AWS Global Accelerator (IPs Estáticos + Failover Inteligente)"]
```

## Pegadinha de Prova
- **Vídeos / conteúdo estático com baixa latência mundial** = **Amazon CloudFront**.
- **Gerenciar registro de domínios + rotear DNS (AWS e fora)** = **Amazon Route 53**.
- **IPs estáticos + roteamento por saúde do endpoint/localização na rede global AWS** = **AWS Global Accelerator**.
