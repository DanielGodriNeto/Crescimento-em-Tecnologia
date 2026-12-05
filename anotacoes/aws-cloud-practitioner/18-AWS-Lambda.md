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
