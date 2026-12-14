# Projeto 03 — Plano Incremental por Versão (1 Curso = 1 Release)

> **Regra do jogo:** Você **não** espera terminar todos os cursos para codar, e **não** cria um repositório novo por curso. Cada curso concluído destrava uma nova release (`git tag`) no **mesmo repositório** da Plataforma RAG, Avaliação & MCP (`Projeto 03`), com PR próprio, métricas novas e matéria-prima para post no LinkedIn seguindo [`posts/INSTRUCOES-POSTS-LINKEDIN.md`](../posts/INSTRUCOES-POSTS-LINKEDIN.md).

| Release | Curso / Certificado vinculado | Status do curso | Foco da entrega no código |
| :-: | :--- | :-: | :--- |
| **`v0.1`** | **Databricks GenAI Fundamentals + Anthropic AI Fluency** | ✅ **Concluído** | Base RAG em Python + `pgvector`/Chroma, chunking configurável, `recall@k`, streaming SSE e Golden Dataset inicial (50–100 casos) |
| **`v0.2`** | **Hugging Face + Anthropic MCP Course** | ⏳ Fila E1 | Servidor MCP em Python (`asyncio` + `httpx` + testes unitários) expondo busca/ferramentas com Structured Outputs (Pydantic) |
| **`v0.3`** | **Hugging Face AI Agents Course** | ⏳ Fila E1 | Agente com Tool Calling + LLM Observability (Langfuse/OpenTelemetry: spans, latência, custo por token, hash de prompt) + guardrails/PII |
| **`v0.4`** | **freeCodeCamp Data Analysis with Python** | ⏳ Fila E1 | Pipeline Eval-First no CI (Promptfoo + Ragas/DeepEval: `faithfulness`, `answer relevance`) + Cohen's Kappa + suíte Prompt Injection |
| **`v1.0`** | **Hugging Face LLM Course** | ⏳ Fila E1 | Experimento replicável de fine-tuning (PyTorch + Transformers / LoRA leve) + 3 estudos de caso públicos em inglês (`case-studies/`) |
| **`v2.0`** | **HF Smol Course + AI Red Teaming (Pleno)** | ⏳ Pleno | Busca Híbrida (BM25 + vetorial + re-ranking), grafo `LangGraph` com roteamento local/frontier, SFT + DPO leve e suíte OWASP LLM Top 10 |

---

## `v0.1` — Fundação RAG, Streaming SSE & Golden Dataset *(Cursos: Databricks GenAI + Anthropic AI Fluency — ✅ Já feitos)*

**Objetivo:** Subir o núcleo RAG reproduzível com streaming e já versionar o Golden Dataset desde o dia 1.
- **O que construir:**
  - Pipeline de ingestão e chunking configurável em Python + banco vetorial **PostgreSQL + `pgvector`** (ou Chroma local com Docker).
  - Endpoint de consulta com resposta em **SSE streaming** e medição base de **`recall@k`**.
  - **Golden Dataset versionado (50–100 casos)** com perguntas, trechos esperados e rubricas iniciais de qualidade (aplicando os princípios de *Delegation / Description / Discernment / Diligence*).
  - `README.md` com diagrama Mermaid do fluxo RAG e instruções reproduzíveis com seeds fixas.
- **Critério de pronto:** `git tag v0.1.0` publicada, `recall@5` baseline medido e documentado no README.
- **Post LinkedIn #1:** Carrossel mostrando como os fundamentos de GenAI + AI Fluency viraram um RAG com Golden Dataset versionado desde a `v0.1.0`.

---

## `v0.2` — Servidor MCP & Structured Outputs *(Curso: Hugging Face + Anthropic MCP Course)*

**Objetivo:** Expor a base de conhecimento como ferramentas padronizadas via Model Context Protocol.
- **O que adicionar sobre a `v0.1`:**
  - **Servidor MCP** próprio em Python (`asyncio` + `httpx`) expondo tools de busca semântica, consulta de metadados e validação de citações.
  - Contratos de entrada/saída com **Structured Outputs (Pydantic)** garantindo respostas tipadas e verificáveis.
  - Suíte `pytest` testando o servidor MCP, tratamento de erros e timeouts com mocks determinísticos.
- **Critério de pronto:** `git tag v0.2.0` com servidor MCP testado no CI e exemplos de conexão no README.
- **Post LinkedIn #2:** *"Construí meu próprio servidor MCP em Python tipado com Pydantic para conectar o RAG a agentes"* (citando curso oficial de MCP).

---

## `v0.3` — Agentes, LLM Observability & Guardrails *(Curso: Hugging Face AI Agents Course)*

**Objetivo:** Dar visibilidade completa de produção sobre custo, latência e segurança de entrada/saída.
- **O que adicionar sobre a `v0.2`:**
  - Fluxo de agente com **Tool Calling** consumindo o servidor MCP da `v0.2`.
  - **LLM Observability** com **Langfuse** (open-source) ou OpenTelemetry capturando spans de retrieval/LLM, latência por etapa, **custo por token** e **SHA-256 do prompt**.
  - Camada de **guardrails e PII stripping** antes do envio ao modelo e na validação da saída.
- **Critério de pronto:** `git tag v0.3.0` com artefatos de trace exportados e testes unitários de PII stripping verdes.

---

## `v0.4` — Eval-First Gate no CI, Cohen's Kappa & Prompt Injection *(Curso: freeCodeCamp Data Analysis with Python)*

**Objetivo:** Transformar avaliação em bloqueio automático de regressão e medir concordância estatística.
- **O que adicionar sobre a `v0.3`:**
  - Pipeline **Eval-First no GitHub Actions** rodando **Promptfoo + Ragas/DeepEval** sobre o Golden Dataset (`faithfulness`, `answer relevance`, `context recall`), bloqueando merge se o score cair abaixo do threshold.
  - Notebook/script com `scipy`/`scikit-learn` calculando **Cohen's Kappa** entre avaliador humano e LLM-as-a-judge.
  - Suíte automatizada de ataques de **Prompt Injection** medindo a taxa de bloqueio.
- **Critério de pronto:** `git tag v0.4.0`, Eval Gate rodando no CI e métrica Kappa registrada no README.

---

## `v1.0` — Fine-Tuning Replicável & 3 Estudos de Caso em Inglês *(Curso: Hugging Face LLM Course)*

> **Marco importante:** Fecha integralmente a **v1 (nível Estágio/Júnior)** do [`03-rag-eval-mcp-studio.md`](03-rag-eval-mcp-studio.md).

**Objetivo:** Provar domínio prático de PyTorch/Transformers e comunicação técnica em inglês para vagas internacionais.
- **O que adicionar sobre a `v0.4`:**
  - Experimento replicável de fine-tuning (**PyTorch + Hugging Face Transformers**, classificador BERT ou **LoRA** leve) com seeds fixas e F1 medido.
  - **3 Estudos de Caso públicos em Inglês** (`case-studies/`):
    1. Rubrica de avaliação + concordância **Cohen's Kappa**;
    2. Análise de falhas e alucinações via traces **Langfuse**;
    3. Relatório de segurança (**Prompt Injection** e guardrails).
- **Critério de pronto:** `git tag v1.0.0`, 3 estudos de caso publicados em `case-studies/` e métricas F1/`faithfulness` no README.
- **Post LinkedIn #3:** Release `v1.0.0` em inglês/português resumindo métricas reais de Eval CI, Langfuse e fine-tuning.

---

## `v2.0` — Upgrade Nível Pleno: Busca Híbrida, LangGraph, DPO & Red Teaming *(Cursos: HF Smol Course + AI Security)*

> **Marco final do repo:** Fecha a **Evolução v2 (Pleno — ML & AI Security)** sem criar outro projeto.

**Objetivo:** Elevar retrieval, roteamento de custo, alinhamento pós-treino e segurança ofensiva de LLMs ao padrão Pleno.
- **O que adicionar sobre a `v1.0`:**
  - **RAG de Produção:** **Busca Híbrida (BM25 + vetorial) + Re-ranking** (`BGE` / cross-encoder) medindo ganho real de `recall@5` no Golden Dataset.
  - **Agentes Stateful & Roteamento de Custo:** grafo stateful (**LangGraph**) com fallback entre modelo local quantizado (`Ollama` / `GGUF`) e modelo frontier, medindo custo por tarefa.
  - **Post-Training & Alignment:** pipeline **SFT + DPO (Direct Preference Optimization)** leve em modelo pequeno comparando baseline vs. modelo alinhado.
  - **AI Red Teaming (OWASP Top 10 for LLM):** suíte sistemática (jailbreak multi-turn, RAG poisoning, tool abuse no MCP) + relatório de taxa de bloqueio.
- **Critério de pronto:** `git tag v2.0.0` com comparativo `recall@5` antes/depois e relatório OWASP LLM publicado.
- **Post LinkedIn #4:** *"Como evoluí uma plataforma RAG+MCP para busca híbrida, DPO e Red Teaming OWASP Top 10 for LLM"*.
