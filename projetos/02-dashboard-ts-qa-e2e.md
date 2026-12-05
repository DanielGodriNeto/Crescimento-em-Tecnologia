# Projeto 02 — Dashboard TypeScript Strict + Suíte QA E2E

> **Objetivo:** Destravar vagas Full-Stack (TypeScript/Next.js/Node) e QA/SDET (Playwright, testes de contrato e documentação de testes) em um único repositório.

## Base do Projeto
Interface web moderna consumindo a API do **Projeto 01** (login, dashboard de tarefas/webhooks, filtros e métricas), acompanhada de uma suíte automatizada de testes E2E, contrato e documentação formal de QA.

## Tecnologias & Stack
- **Frontend:** TypeScript (`strict: true`, zero `any`), Next.js (App Router / SSR), React
- **BFF / Node:** Node.js + Fastify (ou API Routes tipadas) com validação de schema
- **Automação QA:** Playwright E2E (fluxos críticos: login, CRUD, permissões, erro de rede) + 1 spec comparativo em Cypress
- **Testes de Contrato:** Coleção Postman + Newman rodando no CI
- **CI & Portfólio:** GitHub Actions (matrix Node/browsers, upload de traces/vídeos do Playwright em falha, badges verdes no README)

## Metodologia & Entregáveis
1. **Pirâmide de testes:** unitários rápidos + contrato de API + E2E nos fluxos críticos.
2. **Documentação de QA pública:** `docs/TEST_PLAN.md`, casos de teste em Gherkin/Markdown e template de Bug Report reproduzível.
3. **Prova visual:** GIF curto ou link ao vivo (Vercel/Render) + diagrama Mermaid no topo do README.

## Gaps P0/P1 Resolvidos (10)
- **P0:** `#013` Playwright E2E, `#014` Testes de Contrato/API, `#067` TypeScript strict (React + Node), `#112` Diagramas de Arquitetura, `#113` Badges de CI
- **P1:** `#016` Cypress/Selenium, `#021` Plano de Testes & Bug Reports, `#069` Next.js (App Router/SSR), `#071` Node.js Backend, `#114` Demonstrações visuais (GIF/link ao vivo)

---

## Instruções de Feedback & Retorno (Salvar neste folder)
Ao avançar ou concluir este projeto, registre suas anotações **aqui mesmo** (e salve prints/relatórios extras em `Crescimento-em-Tecnologia/anotacoes/projeto-02/`).

- **Status:** `[ ] Não iniciado` | `[ ] Em andamento` | `[ ] Concluído`
- **Link do repositório / demo ao vivo:** 
- **Métricas reais para o CV:** (ex.: nº de cenários E2E, tempo de execução no CI, 0 erros TS strict)
- **Principais aprendizados / dificuldades:**
  - 
- **Bugs reais encontrados e documentados:**
  - 
- **Próximo passo ao retomar:**
  - 
