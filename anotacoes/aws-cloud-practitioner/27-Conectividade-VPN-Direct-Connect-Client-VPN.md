---
tags: [aws, modulo-5, vpn, direct-connect, client-vpn, networking]
---

# 27. Conectividade Híbrida: VPN, Client VPN e AWS Direct Connect

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Comparativo das Conexões com a VPC
| Serviço | Como conecta | Melhor Caso de Uso |
|---|---|---|
| **Virtual Private Gateway (VGW) + Site-to-Site VPN** | Túnel criptografado **pela internet pública** entre data center local e VPC | Conexão segura rápida e econômica entre matriz/escritório e AWS |
| **AWS Client VPN** | Serviço totalmente gerenciado com **autenticação avançada** para usuários individuais | Força de trabalho **remota global** acessando recursos da VPC de forma segura |
| **AWS Direct Connect** | **Conexão física dedicada** (privada, fora da internet pública) entre on-premises e VPC | Alta largura de banda, menor custo de transferência e **rede mais consistente** |

```mermaid
flowchart LR
    Rem["Trabalhador Remoto"] -->|"Auth avançada"| CVPN["AWS Client VPN"] --> VPC["Amazon VPC"]
    DC["Data Center Local"] -->|"Túnel via Internet"| VGW["Site-to-Site VPN / VGW"] --> VPC
    DC -->|"Link físico dedicado"| DX["AWS Direct Connect"] --> VPC
```

## Pegadinha de Prova
- **Funcionários remotos globais + autenticação avançada** = **AWS Client VPN** (não Site-to-Site VPN).
- **Conexão dedicada + maior banda + experiência de rede consistente** = **AWS Direct Connect**.
