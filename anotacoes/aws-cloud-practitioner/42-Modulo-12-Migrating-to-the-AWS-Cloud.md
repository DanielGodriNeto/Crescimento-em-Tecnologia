---
tags: [aws, modulo-12, migration, caf, 6rs, snow-family]
---

# 42. Módulo 12 — Migração para a Nuvem AWS (CAF, 6 Rs e Snow Family)

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## AWS Cloud Adoption Framework (AWS CAF) — 6 Perspectivas
- **Foco em Negócios:** *Business*, *People*, *Governance*.
- **Foco em Tecnologia:** *Platform*, *Security*, *Operations*.

## As 6 Estratégias de Migração (6 Rs)
1. **Rehosting ("Lift and Shift"):** mover sem alterações.
2. **Replatforming ("Lift, Tinker, and Shift"):** pequenas otimizações (ex.: migrar banco para RDS).
3. **Refactoring / Re-architecting:** redesenhar usando recursos cloud-native (ex.: serverless).
4. **Repurchasing:** trocar por um SaaS (ex.: CRM legado → Salesforce).
5. **Retiring:** desligar apps que não são mais necessários.
6. **Retaining:** manter no on-premises por enquanto.

## AWS Snow Family (Transferência Física de Grandes Volumes)
- **AWS Snowcone:** pequeno, portátil, edge computing (TBs).
- **AWS Snowball Edge:** dezenas de TBs + computação na borda.
- **AWS Snowmobile:** caminhão físico para migrar **exabytes / até 100 PB** de data centers inteiros.

## Pegadinha de Prova
- **Lift and Shift** = **Rehosting** | **Redesenhar cloud-native** = **Refactoring** | **Migrar petabytes/exabytes offline** = **Snowball / Snowmobile**.
