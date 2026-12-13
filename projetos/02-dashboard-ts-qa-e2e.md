# Projeto 02 — Dashboard TypeScript Strict + Suíte QA E2E

> **Objetivo:** Destravar vagas Full-Stack (TypeScript/Next.js/Node) e QA/SDET (Playwright, testes de carga/contrato, acessibilidade e documentação de testes) em um único repositório.

## Base do Projeto
Interface web moderna consumindo a API do **Projeto 01** (login com cookies `HttpOnly`/CSRF, dashboard de tarefas/webhooks em tempo real via SSE/WebSockets, filtros e métricas), acompanhada de uma suíte automatizada de testes E2E, regressão visual, carga e documentação formal de QA.

## Cursos E1 que Alimentam este Projeto
- **Provas & Certificados:** TAU Playwright Path (Intro + Advanced) · TAU Cypress + Web API + BDD · TAU Performance/Load + Mobile Testing · Full Stack Open (Univ. of Helsinki) · freeCodeCamp QA + Back End + Responsive Web/Front End · HackerRank Angular

## Tecnologias & Stack
- **Frontend:** TypeScript (`strict: true`, zero `any`), Next.js (App Router / SSR), React, **Tailwind CSS + a11y**, **TanStack Query**, **Zod + React Hook Form**, **Sentry** (error tracking)
- **BFF & Tempo Real:** Node.js + Fastify (ou API Routes tipadas), cookies `HttpOnly` + proteção CSRF/CORS, streaming SSE/WebSockets
- **Automação QA:** Playwright E2E (fluxos críticos + **regressão visual** + checagem de acessibilidade `axe-core`) + 1 spec comparativo em Cypress + feature file **BDD/Gherkin**
- **Contrato & Carga:** Coleção Postman + Newman e teste de carga **k6** (latência p95) rodando no CI
- **Deploy & CI:** Deploy na **Vercel** + GitHub Actions (Vite/ESLint/Prettier, matrix browsers, traces do Playwright em falha, badges verdes no README)

## Metodologia & Entregáveis
1. **Pirâmide de testes completa:** unitários + contrato de API + E2E + regressão visual + carga (`k6`).
2. **Documentação de QA pública:** `docs/TEST_PLAN.md`, cenários BDD/Gherkin e template de Bug Report reproduzível.
3. **Prova visual:** link ao vivo na Vercel + GIF curto de 15s + diagrama Mermaid no topo do README.

## Gaps Resolvidos (10 P0/P1 + 10 P2)
- **P0:** `#3` Playwright E2E, `#6` TypeScript strict (React + Node), `#13` Testes de Contrato/API, `#40` Diagramas de Arquitetura, `#92` Badges de CI
- **P1:** `#25` Node.js Backend, `#37` Plano de Testes & Bug Reports, `#46` Next.js (App Router/SSR), `#49` Cypress/Selenium, `#52` Demonstrações visuais (GIF/link ao vivo)
- **P2:** `#88` Testes de Carga (`k6`), `#100` BDD/Gherkin, `#101` Sentry, `#104` Tailwind + Acessibilidade (a11y), `#106` Regressão Visual, `#108` TanStack Query, `#109` Zod + React Hook Form, `#110` CORS/HttpOnly/CSRF, `#112` Vercel Deploy, `#114` Vite/ESLint/Prettier, `#115` WebSockets/SSE

## Evolução v2 — Nível Pleno (Upgrade no Mesmo Repo)
> *Fazer somente após fechar a v1 acima — eleva entrega segura e segurança web.*
- **Feature Flags & Release Seguro:** implementar toggle de feature flag para habilitar novos widgets/fluxos sem redeploy e testar ambos os estados no Playwright.
- **Contract Gate no PR:** bloquear merge automaticamente se o backend alterar um contrato que quebre o frontend (schema OpenAPI/Zod compartilhado).
- **AppSec Web (Cibersegurança):** configurar **Security Headers** estritos no Next.js (`CSP` com nonce/restrita, `HSTS`, `X-Frame-Options`, `Referrer-Policy`) + testes automatizados no Playwright validando XSS/CSRF e vazamento de sessão.

---

## Instruções de Feedback & Retorno (Salvar neste folder)
Ao avançar ou concluir este projeto, registre suas anotações **aqui mesmo** (e salve prints/relatórios extras em `Crescimento-em-Tecnologia/anotacoes/projeto-02/`).

- **Status:** `[ ] Não iniciado` | `[ ] Em andamento` | `[ ] Concluído`
- **Link do repositório / demo ao vivo:** 
- **Métricas reais para o CV:** (ex.: nº de cenários E2E, p95 no `k6`, 0 erros TS strict, score Lighthouse/a11y)
- **Principais aprendizados / dificuldades:**
  - 
- **Bugs reais encontrados e documentados:**
  - 
- **Próximo passo ao retomar:**
  - 
