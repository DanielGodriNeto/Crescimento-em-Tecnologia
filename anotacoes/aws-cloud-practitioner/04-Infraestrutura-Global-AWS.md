---
tags: [aws, modulo-1, global-infrastructure, regions, az]
---

# 04. Infraestrutura Global AWS

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Hierarquia Física
- **AWS Region (Região):** área geográfica física no mundo (ex.: São Paulo, Paris, Tóquio, Dublin, Ohio, Irlanda `eu-west-1`, Singapura `ap-southeast-1`). Cada Region possui **no mínimo 3 Availability Zones** fisicamente separadas.
- **Availability Zone (AZ):** localização distinta e isolada dentro de uma Region, composta por **1 ou mais data centers discretos** com energia, rede e conectividade redundantes e independentes.
- **Data Center:** prédio(s) com servidores, energia redundante, refrigeração e segurança física.

## Conceitos-Chave de Resiliência
- **High Availability (Alta Disponibilidade):** manter a aplicação acessível com downtime mínimo — se um componente/loja falha, outro assume (analogia: rede de cafeterias com outra unidade a poucas quadras).
- **Fault Tolerance (Tolerância a Falhas):** vai um passo além — projetar resiliência em cada camada para o sistema continuar operando mesmo se múltiplos componentes falharem.
- **Boa prática:** distribuir recursos em **múltiplas AZs** (e múltiplas Regions quando precisa de disaster recovery global).

## Conexões
- Aplicado em [[06-Cloud-no-Mundo-Real-Ecommerce]] (redução de latência + failover multi-AZ).
- Cobrado nas Questões 5 e 6 de [[07-Simulado-Modulo-1]].
