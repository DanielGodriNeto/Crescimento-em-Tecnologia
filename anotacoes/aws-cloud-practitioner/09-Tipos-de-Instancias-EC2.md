---
tags: [aws, modulo-2, ec2, instance-types]
---

# 09. Tipos de Instâncias Amazon EC2

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## As 5 Famílias de Instâncias EC2 (Analogia: Máquinas de Café Específicas)
| Família | Foco | Casos de Uso Típicos |
|---|---|---|
| **General Purpose** | Equilíbrio de CPU, memória e rede | Web servers, repositórios de código, apps corporativos |
| **Compute Optimized** | Alta performance de CPU | Batch processing, servidores de jogos, modelagem científica, analytics de alta CPU |
| **Memory Optimized** | Grande volume de RAM | Bancos de dados in-memory, processamento rápido de grandes datasets em memória |
| **Accelerated Computing** | GPUs / FPGAs dedicadas | Machine Learning, gráficos, cálculos de ponto flutuante |
| **Storage Optimized** | Altíssimo IOPS e throughput de disco local | Data warehousing, analytics de dados históricos locais, bancos NoSQL intensivos em disco |

## Pegadinha de Prova
- **Memory Optimized vs. Storage Optimized:** se a questão falar em *processar grandes datasets rapidamente em memória* → **Memory Optimized**; se falar em *alto throughput de disco local / leitura sequencial rápida em disco* → **Storage Optimized**.

## Ponte 110% (Projeto 01 + Entrevista EN)
- **Projeto 01 / Projeto 03:** API SaaS usa **General Purpose**; fine-tuning PyTorch/LoRA usa **Accelerated Computing** (GPU).
- **Entrevista EN:** *"Which EC2 family would you pick for a high-throughput local disk analytics workload?"* → *"Storage Optimized, because it delivers high sequential read/write access to large local datasets."*
