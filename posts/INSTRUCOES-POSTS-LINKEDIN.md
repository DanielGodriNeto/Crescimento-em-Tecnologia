# Guia de Posts LinkedIn — Estratégia 2026 (Opção A: Projeto + Certificados)

> **Objetivo:** Centralizar as regras reais do algoritmo do LinkedIn (validadas via `last30days` em Dez/2026), onde guardar os rascunhos/resultados e um prompt pronto para colar em qualquer novo chat quando você concluir um projeto ou marco.

---

## 1. O Que Fazer Hoje (Antes de Postar Qualquer Coisa)

Adicione as credenciais na aba **Licenças e certificados** do seu LinkedIn (isso ativa os filtros dos recrutadores sem queimar alcance no feed):

- [ ] **AWS Cloud Essentials – Knowledge Badge**
  - **Organização emissora:** Amazon Web Services (AWS)
  - **URL da credencial:** seu link público do Credly
- [ ] **Rest API (Intermediate)**
  - **Organização emissora:** HackerRank
  - **Data de emissão:** Dezembro de 2026 (`07 Dec, 2026`)
  - **Código da credencial:** `3D53EE0041DD`
  - **URL da credencial:** `https://www.hackerrank.com/certificates/3d53ee0041dd`

---

## 2. Regras de Ouro do Algoritmo LinkedIn (Base `last30days` Dez/2026)

1. **Nunca poste só o print do certificado** ("Feliz em anunciar..."): tem retenção mínima (*dwell time* baixo) e é ignorado ou penalizado no feed. O certificado entra como **prova de apoio** dentro da história de um projeto real.
2. **Grafo de interesse (`360Brew`), não seguidores:** o algoritmo lê o tema técnico do post, cruza com o seu perfil e entrega para engenheiros/recrutadores daquele nicho (Backend Python, Cloud, ML, Cibersegurança).
3. **Sem links externos no corpo do post:** links no texto principal cortam o alcance em 50% a 70%. Coloque os links (GitHub, Credly, HackerRank) apenas no **1º comentário** ou na aba do perfil.
4. **Formato que dá mais alcance e *saves*:** **Carrossel PDF** (5–6 slides com diagrama, trade-off real e métricas) ou **vídeo curto de demo (15–45s)** mostrando o sistema rodando.
5. **Zero "AI slop":** fuja de frases prontas ("No mundo acelerado da tecnologia...", listas genéricas de emojis, adjetivos vazios). Escreva como engenheiro falando com outro engenheiro: **o que quebrou, qual decisão tomou e qual número melhorou**.

---

## 3. Onde Guardar Tudo (`Crescimento-em-Tecnologia/posts/`)

Todo novo post, roteiro de carrossel e resultado pós-publicação deve ser salvo **nesta pasta `posts/`** seguindo a numeração sequencial:

| Arquivo | Tema / Projeto + Certificados | Status |
| :--- | :--- | :---: |
| [`01-mockup-projeto-01-aws-rest-api.md`](01-mockup-projeto-01-aws-rest-api.md) | **Projeto 01 (v1)** + AWS Cloud Essentials + HackerRank REST API + SQL + Redis | `Mockup pronto` |
| `02-projeto-02-ts-qa-playwright.md` | **Projeto 02 (v1)** + TAU Playwright + Full Stack Open + carga `k6` | `Ideia` |
| `03-projeto-03-rag-eval-mcp.md` | **Projeto 03 (v1)** + HF MCP/AI Agents + Langfuse tracing + Eval Gate | `Ideia` |
| `04-projeto-04-dados-duckdb-dbt.md` | **Projeto 04 (v1)** + Databricks + dbt + Kaggle + DuckDB local-first | `Ideia` |
| `05-projeto-05-infra-sec-k8s.md` | **Projeto 05 (v1)** + MS Applied Skills + Linux LFS101/LFS158 + Terraform/Trivy | `Ideia` |
| `06-evolucao-v2-pleno-ml-cyber.md` | **Upgrades v2 (Pleno)** — AppSec (STRIDE/SBOM), RAG híbrido/DPO e SIEM/Zero Trust | `Ideia` |

### O que registrar no arquivo após publicar cada post
No final do `.md` do post, preencha sempre o bloco de retorno:
- Data/hora da publicação e link do post
- Impressões em 24h / 7 dias, **salvamentos (saves)**, comentários técnicos e conexões/abordagens de recrutadores
- O que funcionou no gancho (*hook*) e o que ajustar no próximo

---

## 4. Prompt Pronto para Mandar em Outro Chat

Quando você terminar a v1 de um projeto (ex.: Projeto 01), abra um chat novo e cole exatamente este prompt preenchido:

```text
Leia:
- ~/Documents/Github/Crescimento-em-Tecnologia/posts/INSTRUCOES-POSTS-LINKEDIN.md
- ~/Documents/Github/Crescimento-em-Tecnologia/projetos/01-api-saas-producao.md (ou o projeto correspondente)
- ~/Documents/Github/Crescimento-em-Tecnologia/posts/01-mockup-projeto-01-aws-rest-api.md

Acabei de concluir o Projeto [XX] com estes dados reais:
- Repositório GitHub: [URL]
- Deploy/demo: [URL]
- Métricas reais medidas: [ex.: cobertura pytest-cov 84%, latência p95 38ms, 0 vulnerabilidades críticas no Trivy]
- Bug/decisão técnica real que enfrentei: [descrever em 2-3 linhas]
- Certificados/badges concluídos junto: [listar]

Com base nas regras do INSTRUCOES-POSTS-LINKEDIN.md:
1. Atualize ou crie o arquivo em `Crescimento-em-Tecnologia/posts/` com a versão final do post (copy humana anti-AI-slop, sem links externos no corpo, 1º comentário com links e roteiro de 6 slides para carrossel PDF).
2. Me entregue o texto pronto para copiar e o checklist de publicação.
```
