---
tags: [aws, modulo-8, ai-ml, bedrock, sagemaker, analytics]
---

# 38. Módulo 8 — AI/ML e Data Analytics na AWS

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Serviços de IA Generativa & Machine Learning
- **Amazon Bedrock:** serviço totalmente gerenciado para construir apps de **IA Generativa** via API usando Foundation Models (Claude, Titan, Llama, etc.) sem gerenciar infraestrutura.
- **Amazon SageMaker:** plataforma completa para **construir, treinar e implantar modelos de ML** em escala.
- **Serviços de IA prontos (API):** **Rekognition** (imagem/vídeo), **Comprehend** (NLP/sentimento), **Transcribe** (fala → texto), **Polly** (texto → fala), **Lex** (chatbots/voz), **Translate** (tradução).

## Serviços de Data Analytics
- **Amazon Athena:** queries SQL **serverless** diretamente em arquivos no Amazon S3.
- **AWS Glue:** serviço **ETL serverless** (descoberta de schema, catálogo e transformação).
- **Amazon QuickSight:** dashboards de **BI** escaláveis na nuvem.
- **Amazon Kinesis:** ingestão e processamento de **dados em streaming** em tempo real.

```mermaid
flowchart LR
    S3["Amazon S3 (Data Lake)"] --> Glue["AWS Glue (ETL)"] --> Athena["Amazon Athena (SQL)"] --> QS["QuickSight (BI)"]
    GenAI["Apps GenAI"] --> Bedrock["Amazon Bedrock (FMs)"]
    ML["Custom ML"] --> SM["Amazon SageMaker"]
```

## Pegadinha de Prova & Ponte 110%
- **Pegadinha:** **Bedrock** = consumir Foundation Models de GenAI via API; **SageMaker** = treinar e hospedar modelos customizados de ML.
- **Projeto 03 & 04:** seu RAG/Eval conversa diretamente com **Amazon Bedrock**, e seu pipeline ETL/BI espelha **S3 + Glue + Athena + QuickSight**.
