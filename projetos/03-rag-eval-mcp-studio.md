# Projeto 03 — Plataforma RAG, Avaliação de LLMs & Servidor MCP

> **Objetivo:** Transformar experiência privada em IA em prova pública forte para vagas de AI Engineer, GenAI e AI Evaluation (incluindo remotas em USD).

## Base do Projeto
Sistema de busca e resposta (RAG) sobre base técnica com **servidor MCP** próprio, acompanhado de uma **suíte pública de avaliação de LLMs** (rubricas, safety/prompt injection e métricas de concordância) e um experimento replicável de fine-tuning/classificação.

## Tecnologias & Stack
- **RAG & Vector DB:** Python, PostgreSQL + `pgvector` (ou Chroma), chunking configurável, medição de `recall@k`
- **Agentes & Tooling:** Servidor MCP em Python (com testes unitários), Structured Outputs e Tool Calling
- **Avaliação & Safety:** Promptfoo + Ragas/DeepEval no CI, suíte de ataques de Prompt Injection + guardrails/allowlist
- **ML / Fine-Tuning:** PyTorch + Hugging Face Transformers (classificador BERT ou LoRA leve em Colab/local) com relatório de métricas
- **Estatística:** `scipy`/`scikit-learn` para concordância entre avaliadores (Cohen's Kappa)

## Metodologia & Entregáveis
1. **Eval-driven development:** toda mudança de prompt/chunking roda assertions automáticas no CI via Promptfoo.
2. **3 Estudos de Caso públicos em Inglês** (`case-studies/`): rubrica de avaliação, análise de erros/viés e relatório de segurança (Prompt Injection).
3. **Reprodutibilidade:** seeds fixas, dataset de avaliação versionado e diagrama de fluxo RAG/MCP no README.

## Gaps P0/P1 Resolvidos (10)
- **P0:** `#054` Portfólio público de Avaliação & Rubricas de LLM, `#056` RAG + Vector DB, `#112` Diagramas de Arquitetura
- **P1:** `#055` PyTorch / Hugging Face completo, `#057` MCP & Agentes Estruturados, `#058` Frameworks de Eval (Promptfoo/Ragas/DeepEval), `#059` Estatística Inferencial & Cohen's Kappa, `#060` Structured Outputs / Tool Calling, `#066` Segurança de LLMs (Prompt Injection & Guardrails), `#116` Escrita técnica em Inglês

---

## Instruções de Feedback & Retorno (Salvar neste folder)
Ao avançar ou concluir este projeto, registre suas anotações **aqui mesmo** (e salve estudos de caso/relatórios extras em `Crescimento-em-Tecnologia/anotacoes/projeto-03/`).

- **Status:** `[ ] Não iniciado` | `[ ] Em andamento` | `[ ] Concluído`
- **Link do repositório / case studies:** 
- **Métricas reais para o CV:** (ex.: `recall@5`, Cohen's Kappa, taxa de bloqueio de Prompt Injection, F1 do classificador)
- **Principais aprendizados / dificuldades:**
  - 
- **Achados dos estudos de caso em inglês:**
  - 
- **Próximo passo ao retomar:**
  - 
