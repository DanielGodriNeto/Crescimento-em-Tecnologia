# Projeto 03 — Plataforma RAG, Avaliação de LLMs & Servidor MCP

> **Objetivo:** Transformar experiência privada em IA em prova pública forte para vagas de AI Engineer, GenAI e AI Evaluation (incluindo remotas em USD), alinhada ao padrão de produção 2026 (Eval-First + Tracing + Guardrails).

## Base do Projeto
Sistema de busca e resposta (RAG) em streaming sobre base técnica com **servidor MCP** próprio, **observabilidade de LLM (spans, latência, custo por token e hash de prompt)**, **suíte pública de avaliação** sobre Golden Dataset versionado (rubricas, `faithfulness`, `answer relevance`, Prompt Injection e concordância Cohen's Kappa) e um experimento replicável de fine-tuning.

## Cursos E1 que Alimentam este Projeto
- **Provas & Certificados:** Hugging Face + Anthropic MCP Course · Hugging Face AI Agents Course · Hugging Face LLM Course · Databricks Generative AI Accreditation · freeCodeCamp Data Analysis with Python (estatística)

## Tecnologias & Stack
- **RAG & Vector DB:** Python, PostgreSQL + `pgvector` (ou Chroma), chunking configurável, medição de `recall@k`, respostas via **SSE streaming**
- **Agentes & Tooling:** Servidor MCP em Python (`asyncio` + `httpx` + testes unitários), Structured Outputs (Pydantic) e Tool Calling
- **Avaliação (Eval-First) & Safety:** **Golden Dataset versionado (50–100 casos)**, Promptfoo + Ragas/DeepEval no CI como gate de regressão (`faithfulness`, `answer relevance`, `context recall`), suíte de ataques de **Prompt Injection** + guardrails/PII stripping
- **LLM Observability (Mercado 2026):** **Langfuse** (open-source) ou OpenTelemetry capturando spans de retrieval/LLM, latência, custo de tokens e SHA-256 do prompt
- **ML / Fine-Tuning & Estatística:** PyTorch + Hugging Face Transformers (classificador BERT ou LoRA leve) + `scipy`/`scikit-learn` para **Cohen's Kappa**

## Metodologia & Entregáveis
1. **Eval-driven development no CI:** toda mudança de prompt/chunking roda o Golden Dataset no Promptfoo/Ragas e bloqueia merge se métricas caírem.
2. **3 Estudos de Caso públicos em Inglês** (`case-studies/`): rubrica de avaliação + Kappa, análise de falhas/alucinações via traces Langfuse e relatório de segurança (Prompt Injection).
3. **Reprodutibilidade:** seeds fixas, artefatos de trace exportados e diagrama Mermaid de fluxo RAG/MCP/Tracing no README.

## Gaps Resolvidos (10 P0/P1 + Mercado 2026)
- **P0:** `#9` Portfólio público de Avaliação & Rubricas de LLM, `#10` RAG + Vector DB, `#40` Diagramas de Arquitetura
- **P1:** `#23` PyTorch / Hugging Face completo, `#38` Frameworks de Eval (Promptfoo/Ragas/DeepEval), `#42` MCP & Agentes Estruturados, `#43` Segurança de LLMs (Prompt Injection & Guardrails), `#54` Escrita técnica em Inglês, `#60` Structured Outputs / Tool Calling, `#64` Estatística Inferencial & Cohen's Kappa
- **P2 & Mercado 2026:** `#115` Streaming SSE, **Tracing de LLMs (Langfuse/token cost/latência)**, **Golden Dataset versionado + CI Eval Gate (`faithfulness`/`relevance`)**

## Evolução v2 — Nível Pleno (Upgrade no Mesmo Repo — Foco ML & AI Security)
> *Fazer somente após fechar a v1 acima — aproxima o projeto de vaga Pleno em ML/AI Engineering e AI Security.*
- **RAG de Produção:** evoluir de busca vetorial simples para **Busca Híbrida (BM25 + vetorial) + Re-ranking** (ex.: `BGE` / cross-encoder) medindo ganho de `recall@5` no Golden Dataset.
- **Agentes Stateful & Roteamento de Custo:** evoluir o fluxo para grafo stateful (`LangGraph`) com fallback entre modelo local quantizado (`Ollama` / `GGUF`) e modelo frontier, medindo custo por tarefa.
- **Post-Training & Alignment (ML):** aplicar **SFT + DPO (Direct Preference Optimization)** leve em modelo pequeno (baseado no *Hugging Face Smol Course*) comparando baseline vs. modelo alinhado.
- **AI Red Teaming (Cibersegurança):** criar suíte sistemática cobrindo **OWASP Top 10 for LLM Applications** (jailbreak multi-turn, exfiltração de prompt/dados via RAG poisoning, tool abuse no MCP) + relatório de taxa de bloqueio.

---

## Instruções de Feedback & Retorno (Salvar neste folder)
Ao avançar ou concluir este projeto, registre suas anotações **aqui mesmo** (e salve estudos de caso/relatórios extras em `Crescimento-em-Tecnologia/anotacoes/projeto-03/`).

- **Status:** `[ ] Não iniciado` | `[ ] Em andamento` | `[ ] Concluído`
- **Link do repositório / case studies:** 
- **Métricas reais para o CV:** (ex.: `recall@5`, `faithfulness`, Cohen's Kappa, taxa de bloqueio de Prompt Injection, F1 do classificador)
- **Principais aprendizados / dificuldades:**
  - 
- **Achados dos estudos de caso em inglês:**
  - 
- **Próximo passo ao retomar:**
  - 
