# Post 01 — Projeto 01 (`v0.1.0` + `v0.2.0`) + AWS Cloud Essentials + HackerRank REST API

> **Status:** Publicado em `2026-12-08` (métricas reais da release `v0.2.0` do `pulsehook-api`).  
> **Formato:** Carrossel PDF (6 slides) + legenda técnica curta + links apenas no 1º comentário.  
> **Print real para compor o carrossel:** [`anotacoes/projeto-01/swagger-ui-v0.2.0.png`](../anotacoes/projeto-01/swagger-ui-v0.2.0.png)  
> **Foco de nicho (Grafo de Interesse):** Backend Python, APIs REST, Cloud AWS e DevSecOps júnior/estágio.

---

## 1. Roteiro do Carrossel PDF (6 Slides — o que gera *dwell time* e *saves*)

> *Por que carrossel?* Cada passada de slide segura o leitor por 15–30s e aumenta muito a chance de **salvar o post** como referência de arquitetura.

- **Slide 1 (Capa — gancho direto):**
  - Título: **Subi uma API REST versionada em Docker HTTPS e CI sem chaves estáticas na AWS**
  - Subtítulo: `pulsehook-api (v0.2.0) · FastAPI · Pydantic v2 · Nginx TLS 1.3 · AWS OIDC`
  - Visual: fundo escuro limpo, 1 mini badge no canto (*Projeto 01 · v0.2.0 · Código aberto*).
- **Slide 2 (O problema que quis resolver):**
  - "Tutorial faz CRUD rodar em HTTP no `localhost`. Em produção, a API precisa de contrato estrito, paginação determinística, tratamento uniforme de erros e pipeline sem credenciais fixas."
  - O que entrou até a `v0.2.0`:
    - 12 rotas versionadas (`/healthz`, `/api/v1/tasks`, `/api/v1/webhooks` + `test-preview`) no Swagger OAS 3.1
    - Arquitetura limpa com domínio puro, máquina de estados `TaskStatus` e `Protocol` ports (prontos para plugar PostgreSQL na `v0.3.0` sem mexer nas rotas)
    - Paginação dual (cursor Base64url opaco com tie-breaker `(created_at, UUID)` + offset) e erros RFC 9457 (`application/problem+json`)
- **Slide 3 (Arquitetura atual `v0.2.0` + Print do Swagger):**
  - Diagrama curto + print real de `anotacoes/projeto-01/swagger-ui-v0.2.0.png`:
  - `Cliente -> Nginx 1.27 (TLS 1.3 / HSTS / Redirect 301) -> FastAPI (Python 3.12 + uv, non-root UID 10001) -> Domain Ports (in-memory na v0.2.0)`
  - Caixa lateral: `IaC AWS Free Tier (Terraform + CloudFormation: S3 privado/AES256, EC2 t3.micro SSM opcional, IAM Role OIDC restrita a main e tags v*) -> GitHub Actions CI + OIDC (0 chaves estáticas)`.
- **Slide 4 (Decisão técnica real / Os 4 bugs que o Schemathesis achou):**
  - **"Por que fuzzing OpenAPI com Schemathesis v4 salvou o contrato da API antes da tag `v0.2.0`"**
  - Na bateria automatizada contra o schema OAS 3.1, o Schemathesis encontrou 4 falhas reais de contrato que passaram pelos testes manuais:
    1. `405 Method Not Allowed` sem o header `Allow` exigido pela RFC 9110 (o handler RFC 9457 omitia headers originais da `HTTPException`).
    2. Coerção frouxa em `due_at`: Pydantic v2 aceitava inteiro `0` como epoch `1970-01-01T00:00:00Z`, embora o OpenAPI declarasse `string($date-time)`.
    3. Restrição oculta de tags: limite de 32 caracteres só existia no validador Python e não aparecia no JSON Schema do Swagger.
    4. Status `400` não documentado no OpenAPI para payloads JSON malformados.
  - Todos os 4 foram corrigidos antes de fechar a release.
- **Slide 5 (Números reais medidos na `v0.2.0`, zero chute):**
  - Cobertura `pytest --cov=pulsehook` (branch + line): **97,31%** (`675` statements / `106` branches; meta `>= 80%`)
  - Testes automatizados: **50/50** passando em `9,45s` (`37` unit/integração + `13` fuzzing OpenAPI com Schemathesis v4)
  - Qualidade estática: **`mypy --strict`** (`disallow_any_explicit = true`) com **0 erros** em 30 arquivos · **`ruff`** com **0 issues** em 34 arquivos
  - Contrato E2E sobre HTTPS (Newman contra Docker Compose / Nginx TLS 1.3): **12/12 requests**, **19/19 assertions**, **7ms de latência média** (min `4ms`, max `37ms`)
  - Credenciais estáticas da AWS no GitHub Secrets: **0** (OIDC + IaC)
- **Slide 6 (Prova + CTA):**
  - "Para validar a base teórica junto com o código real, fechei as duas primeiras etapas da trilha:"
  - **AWS Cloud Essentials – Knowledge Badge** (`v0.1.0` — OIDC + IaC Terraform/CloudFormation) + **HackerRank REST API (Intermediate)** (`ID: 3D53EE0041DD` — `v0.2.0` — OAS 3.1, paginação dual e RFC 9457).
  - Próximo passo já mapeado: `v0.3.0` trocando o repositório em memória por PostgreSQL 16 + SQLAlchemy 2.0 async + Alembic + `EXPLAIN ANALYZE`.
  - CTA: "Link do repositório e das credenciais verificáveis no **1º comentário**. Você já rodou fuzzing de contrato OpenAPI com Schemathesis nas suas APIs?"

---

## 2. Copy da Legenda (Sem Links Externos no Corpo)

```text
Fazer uma API responder 200 OK em HTTP no localhost é fácil. O difícil é garantir contrato estrito, HTTPS endurecido e CI na AWS sem guardar nenhuma chave estática.

Estou construindo a pulsehook-api de forma incremental: 1 certificação técnica concluída = 1 release nova no mesmo repositório. Fechei agora as tags v0.1.0 e v0.2.0.

O que entrou nessa base (com números medidos no CI):

1. Infra e deploy sem chaves estáticas (v0.1.0): IaC Free Tier em Terraform e CloudFormation com GitHub Actions autenticando na AWS via OIDC (0 AWS_ACCESS_KEY_ID fixas), container non-root (UID 10001) e Nginx 1.27 com TLS 1.3 e HSTS.
2. Contrato REST e arquitetura limpa (v0.2.0): 12 rotas versionadas (/api/v1/tasks, /api/v1/webhooks e /healthz) em FastAPI + Pydantic v2 (extra="forbid"), erros padronizados em RFC 9457 e paginação dual (cursor Base64url opaco + offset).
3. Protocol ports prontos para banco real: a camada de domínio já isola os repositórios para plugar PostgreSQL 16 na v0.3.0 sem reescrever as rotas.
4. O achado que valeu o projeto: ao rodar Schemathesis v4 contra o Swagger OAS 3.1, o fuzzer pegou 4 bugs reais de contrato antes do release — incluindo 405 sem header Allow (RFC 9110), inteiro 0 virando timestamp em due_at, limite de tags ausente no JSON Schema e 400 não documentado.

Resultado na tag v0.2.0 (CI 100% verde):
• 97,31% de cobertura (branch + line) no pytest-cov
• 50/50 testes passando em 9,45s (37 unit/integração + 13 Schemathesis)
• mypy --strict (0 erros em 30 arquivos) e ruff (0 problemas em 34 arquivos)
• Newman E2E sobre HTTPS: 12/12 requests, 19/19 assertions, 7ms de latência média

Esse ciclo validou na prática os conhecimentos das credenciais AWS Cloud Essentials e HackerRank REST API (Intermediate).

Você costuma testar suas APIs só com casos felizes ou já usa fuzzing de OpenAPI no CI?

(Repositório completo no GitHub e links verificáveis das credenciais estão no primeiro comentário.)

#Python #FastAPI #Backend #AWS #RESTAPI #Docker
```

---

## 3. Texto do 1º Comentário (Postar logo após publicar)

```text
Links do projeto e das validações citadas no post:

• Repositório no GitHub (pulsehook-api v0.1.0 + v0.2.0): https://github.com/DanielGodriNeto/pulsehook-api
• Release v0.2.0: https://github.com/DanielGodriNeto/pulsehook-api/releases/tag/v0.2.0
• Certificado HackerRank REST API (Intermediate): https://www.hackerrank.com/certificates/3d53ee0041dd
• Badge AWS Cloud Essentials (Credly): [LINK_DO_CREDLY_AWS]
```

---

## 4. Registro Pós-Publicação (Preencher após postar)

- **Data/hora da publicação:** `2026-12-08 14:28` (horário de Brasília)
- **Link do post:** https://www.linkedin.com/feed/update/urn:li:activity:7536119276102131714/ (`https://lnkd.in/p/dJBWCzvx`)
- **Mídia anexada:** `swagger-ui-v0.2.0.png`, `aws-cloud-practitioner-certificate.png`, `hackerrank-rest-api-certificate.png`
- **Impressões (24h / 7d):**
- **Salvamentos (Saves) / Comentários / Abordagens de recrutadores:**
- **Aprendizados para o Post 02:**
