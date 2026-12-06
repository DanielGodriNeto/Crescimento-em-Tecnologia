---
tags: [aws, modulo-6, simulado, revisao]
---

# 36. Simulado — Módulo 6: Storage (19 Questões)

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Parte A — Questões Oficiais do Assessment (15 Questões)

### Q1. Definição de Amazon EBS ([[31-Block-Storage-EBS-e-Instance-Store]])
Qual afirmação melhor descreve o Amazon EBS?
<details><summary>Ver resposta</summary><b>Resposta:</b> Serviço de armazenamento em bloco que fornece <b>volumes persistentes</b> para instâncias EC2.</details>

### Q2. Block Storage Persistente + Redimensionável + Snapshots ([[31-Block-Storage-EBS-e-Instance-Store]])
E-commerce precisa de block storage persistente de baixa latência, anexável/desanexável, redimensionável sem parar a EC2 e com backups point-in-time. Qual serviço?
<details><summary>Ver resposta</summary><b>Resposta:</b> <b>Amazon EBS</b>.</details>

### Q3. Dados Temporários de ML com Máximo I/O ([[31-Block-Storage-EBS-e-Instance-Store]])
App de ML precisa da maior performance de I/O possível para datasets temporários que não precisam persistir após parar a EC2. Qual serviço?
<details><summary>Ver resposta</summary><b>Resposta:</b> <b>Amazon EC2 Instance Store</b>.</details>

### Q4. Backups Regulares, Ambientes de Teste e DR de Volumes EBS ([[31-Block-Storage-EBS-e-Instance-Store]])
Qual recurso cria backups point-in-time (completos ou incrementais) de volumes EBS para testes e DR?
<details><summary>Ver resposta</summary><b>Resposta:</b> <b>EBS Snapshots</b>.</details>

### Q5. Definição de Amazon S3 ([[32-Object-Storage-Amazon-S3-e-Classes]])
Qual afirmação melhor descreve o Amazon S3?
<details><summary>Ver resposta</summary><b>Resposta:</b> Serviço escalável de <b>object storage</b> para armazenar e recuperar qualquer volume de dados de qualquer lugar na web.</details>

### Q6. Distribuição de Imagens/Vídeos com URLs e Lifecycle ([[32-Object-Storage-Amazon-S3-e-Classes]])
Agência de marketing precisa de capacidade ilimitada, alta durabilidade, compartilhamento por URL, organização por cliente e controle de acesso. Qual serviço?
<details><summary>Ver resposta</summary><b>Resposta:</b> <b>Amazon S3</b>.</details>

### Q7. Função das Amazon S3 Storage Classes ([[32-Object-Storage-Amazon-S3-e-Classes]])
Qual é a função principal das S3 Storage Classes?
<details><summary>Ver resposta</summary><b>Resposta:</b> Oferecer diferentes opções de armazenamento otimizadas para <b>diferentes casos de uso e padrões de acesso</b>.</details>

### Q8. Precificação das S3 Storage Classes ([[32-Object-Storage-Amazon-S3-e-Classes]])
Qual característica define a precificação das S3 Storage Classes?
<details><summary>Ver resposta</summary><b>Resposta:</b> Varia com base em <b>custo de armazenamento/GB, taxas de retrieval e duração mínima de armazenamento</b>.</details>

### Q9. Definição de Amazon EFS ([[33-File-Storage-EFS-e-FSx]])
Qual afirmação melhor descreve o Amazon EFS?
<details><summary>Ver resposta</summary><b>Resposta:</b> Sistema de arquivos elástico totalmente gerenciado que <b>escala automaticamente</b> conforme arquivos são adicionados ou removidos.</details>

### Q10. Sistema de Arquivos Linux Compartilhado por Múltiplas EC2 ([[33-File-Storage-EFS-e-FSx]])
Time dev precisa de storage centralizado Linux (POSIX/NFS) acessado simultaneamente por várias instâncias EC2 sem planejar capacidade. Qual serviço?
<details><summary>Ver resposta</summary><b>Resposta:</b> <b>Amazon EFS</b>.</details>

### Q11. Definição de Amazon FSx ([[33-File-Storage-EFS-e-FSx]])
Qual afirmação melhor descreve o Amazon FSx?
<details><summary>Ver resposta</summary><b>Resposta:</b> Serviço totalmente gerenciado que fornece file storage escalável construído sobre <b>sistemas de arquivos amplamente usados</b> (Windows, Lustre, OpenZFS, NetApp ONTAP).</details>

### Q12. Compartilhamento Windows com SMB + Active Directory + Deduplicação ([[33-File-Storage-EFS-e-FSx]])
Time de design precisa migrar file shares Windows com SMB, Active Directory, deduplicação e latência sub-milissegundo. Qual serviço?
<details><summary>Ver resposta</summary><b>Resposta:</b> <b>Amazon FSx for Windows File Server</b>.</details>

### Q13. Definição de AWS Storage Gateway ([[34-Hybrid-Storage-Gateway-e-Elastic-DR]])
Qual afirmação melhor descreve o AWS Storage Gateway?
<details><summary>Ver resposta</summary><b>Resposta:</b> Solução de <b>storage híbrido</b> que dá a aplicações on-premises acesso a armazenamento em nuvem praticamente ilimitado.</details>

### Q14. Definição de AWS Elastic Disaster Recovery ([[34-Hybrid-Storage-Gateway-e-Elastic-DR]])
Qual afirmação melhor descreve o AWS Elastic Disaster Recovery?
<details><summary>Ver resposta</summary><b>Resposta:</b> Minimiza downtime e perda de dados com recuperação rápida e confiável *point-in-time* de apps on-premises e cloud usando storage acessível e computação mínima.</details>

### Q15. Migração Gradual de Arquivos Locais para S3 com Cache Local ([[34-Hybrid-Storage-Gateway-e-Elastic-DR]])
Indústria quer migrar desenhos de engenharia on-premises gradualmente para a AWS mantendo acesso local de baixa latência. Qual serviço?
<details><summary>Ver resposta</summary><b>Resposta:</b> <b>AWS Storage Gateway – File Gateway</b>.</details>
