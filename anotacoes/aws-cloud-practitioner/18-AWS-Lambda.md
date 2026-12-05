---
tags: [aws, modulo-3, lambda, serverless, event-driven]
---

# 18. AWS Lambda

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Conceitos-Chave
- **AWS Lambda:** serviço de computação serverless orientado a eventos (*event-driven*).
- **Como funciona:** você sobe o código, define um **gatilho (trigger)** — ex.: upload de imagem no Amazon S3, chamada HTTP ou mensagem em fila — e o Lambda executa e escala automaticamente conforme o volume de eventos.
- **Quando usar:** processamento automático de arquivos (ex.: redimensionar imagens ao subir no S3), microsserviços leves, automações sob demanda.
- **Quando NÃO usar:** bancos de dados relacionais complexos, servidores web que exigem controle total do OS ou cargas HPC que rodam por várias horas contínuas.

```mermaid
flowchart LR
    S3["Upload de Imagem no S3"] -->|"Trigger / Evento"| L["AWS Lambda"]
    L -->|"Escala automática"| Out["Imagem Redimensionada"]
```

## Pegadinha de Prova
- **Melhor caso de uso clássico:** processar imagens automaticamente assim que usuários fazem upload para um bucket S3.

## Ponte 110% (Entrevista EN + Projeto 01)
- **Projeto 01:** usar Lambda (ou função serverless equivalente) para processar webhooks ou gerar miniaturas de arquivos enviados ao S3 sem manter um servidor 24/7 ligado.
- **Entrevista EN:** *"When would you choose AWS Lambda over EC2?"* → *"For short-lived, event-driven workloads like S3 file processing where automatic scaling and zero idle cost matter."*
