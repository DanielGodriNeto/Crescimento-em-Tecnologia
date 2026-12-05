---
tags: [aws, modulo-2, cli, sdk, console, api]
---

# 10. Como Provisionar Recursos na AWS (Console, CLI e SDK)

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Tudo na AWS é API
Qualquer ação (lançar EC2, parar instância, criar bucket) é uma **requisição de API**. Existem 3 formas principais de interagir:
1. **AWS Management Console:** interface web visual — ótima para aprendizado, exploração e tarefas pontuais.
2. **AWS CLI (Command Line Interface):** terminal — ideal para **automação e scripts**, reduzindo passos manuais e erros humanos.
3. **AWS SDK (Software Development Kit):** bibliotecas em Python (`boto3`), JS, Java, Go — para chamar serviços AWS diretamente do código da sua aplicação.

```mermaid
flowchart LR
    U["Você / App"] --> C["Management Console (Visual)"]
    U --> CLI["AWS CLI (Automação/Scripts)"]
    U --> SDK["AWS SDK / boto3 (Código)"]
    C & CLI & SDK --> API["AWS APIs"]
```

## Serviços Gerenciados vs. Não Gerenciados
- **Não gerenciado (ex.: EC2):** você gerencia o OS, patches, escalonamento e configuração (mais controle, mais trabalho — veja [[05-Modelo-de-Responsabilidade-Compartilhada]]).
- **Gerenciado (ex.: SQS, SNS, Lambda):** a AWS cuida do provisionamento, patches e disponibilidade base.

## Ponte 110% (Projeto 01)
- No **Projeto 01**, use `boto3` (AWS SDK para Python) para upload de arquivos no S3 e **AWS CLI** no GitHub Actions para automação de deploy.
