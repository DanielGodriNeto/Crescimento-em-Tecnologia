# Projeto 02 — Plano Incremental por Versão (1 Curso = 1 Release)

> **Regra do jogo:** Você **não** espera terminar todos os cursos para codar, e **não** cria um repositório novo por curso. Cada curso concluído destrava uma nova release (`git tag`) no **mesmo repositório** do Dashboard & Suíte QA E2E (`Projeto 02`), consumindo a API do **Projeto 01** (`pulsehook-api`), com PR próprio, métricas novas e matéria-prima para post no LinkedIn seguindo [`posts/INSTRUCOES-POSTS-LINKEDIN.md`](../posts/INSTRUCOES-POSTS-LINKEDIN.md).

| Release | Curso / Certificado vinculado | Status do curso | Foco da entrega no código |
| :-: | :--- | :-: | :--- |
| **`v0.1`** | **TAU — Introduction to Playwright** (`cdc03542`) | ✅ **Concluído** | Scaffold Dashboard TS strict + suíte Playwright base (POM, locators resilientes, `toHaveScreenshot`, Trace Viewer, `docs/TEST_PLAN.md`, CI) |
| **`v0.2`** | **TAU — Advanced Playwright** (`5b3ae3ab`) | ✅ **Concluído** | Auth otimizada (`storageState` / `HttpOnly`), Dynamic POM & Fixtures, testes híbridos API + UI (`request`/`route`), matrix de browsers |
| **`v0.3`** | **TAU Locator Strategies + Cypress + Web API + BDD** | ⏳ Em andamento | Refinamento de seletores, 1 spec comparativo em Cypress, cenários BDD/Gherkin, Postman/Newman no CI e template de Bug Report |
| **`v0.4`** | **Full Stack Open + freeCodeCamp (Front/Back/QA)** | ⏳ Fila E1 | Integração real com `pulsehook-api` (TanStack Query, Zod + React Hook Form, SSE/WebSockets), acessibilidade `axe-core` e deploy na Vercel |
| **`v1.0`** | **TAU Performance/Load + Mobile Testing** | ⏳ Fila E1 | Testes de carga `k6` (latência p95 no CI), Sentry, responsividade/mobile, link ao vivo + GIF 15s no README |
| **`v2.0`** | **Evolução Pleno — AppSec Web & Contract Gate** | ⏳ Pleno | Feature Flags testadas nos dois estados no Playwright, Contract Gate OpenAPI/Zod no PR e Security Headers (`CSP`, `HSTS`, XSS/CSRF) |

---

## `v0.1` — Fundação Dashboard TS Strict & Suíte Playwright Base *(Curso: TAU Introduction to Playwright — ✅ Já feito)*

**Objetivo:** Subir o esqueleto do dashboard em TypeScript estrito e estabelecer a base da suíte E2E com Page Object Model.
- **O que construir:**
  - Scaffold **Next.js (App Router) + React + Tailwind CSS** com `tsconfig.json` em `strict: true` (zero `any`) e ESLint/Prettier.
  - Telas iniciais (listagem e detalhes de webhooks/tarefas com dados mockados/tipados).
  - Suíte base em `@playwright/test`: estrutura **Page Object Model (POM)**, locators resilientes (`getByRole`, `getByLabel`, `getByTestId`), assertions auto-retrying, regressão visual nativa (`toHaveScreenshot`) e **Trace Viewer** em falhas.
  - `docs/TEST_PLAN.md` inicial + workflow no GitHub Actions rodando lint, typecheck e Playwright headless + diagrama Mermaid no README.
- **Critério de pronto:** `git tag v0.1.0` publicada, 0 erros `tsc --noEmit`, suíte Playwright base verde no CI.
- **Post LinkedIn #1:** Carrossel mostrando o `TAU Introduction to Playwright` aplicado direto no POM + Trace Viewer + regressão visual do dashboard.

---

## `v0.2` — Auth Otimizada, Fixtures & Testes Híbridos API + UI *(Curso: TAU Advanced Playwright — ✅ Já feito)*

**Objetivo:** Escalar a suíte E2E eliminando lentidão de login repetido e isolando dependências externas via rede.
- **O que adicionar sobre a `v0.1`:**
  - Autenticação otimizada via **`storageState`** e suporte a cookies `HttpOnly` / proteção CSRF.
  - **Dynamic POM & Custom Fixtures** do Playwright compartilhando estado de setup/teardown limpo entre specs.
  - Testes híbridos API + UI usando `APIRequestContext` (`request`) e interceptação/mock determinístico (`page.route`) para cenários de erro `500`/timeout.
  - Massa de dados determinística + matrix cross-browser (Chromium, Firefox, WebKit) no GitHub Actions.
- **Critério de pronto:** `git tag v0.2.0` com matrix de browsers verde e redução medida no tempo de execução da suíte via `storageState`.
- **Post LinkedIn #2:** *"Como reduzi o tempo da suíte E2E com `storageState`, Fixtures dinâmicos e mocking de rede no Playwright"* (citando `TAU Advanced Playwright`).

---

## `v0.3` — Seletores Resilientes, Cypress Comparativo, Contrato & BDD *(Cursos: TAU Locator Strategies + Cypress + Web API + BDD)*

**Objetivo:** Provar domínio multi-ferramenta de QA, BDD legível por negócio e testes de contrato automatizados.
- **O que adicionar sobre a `v0.2`:**
  - Auditoria e padronização de seletores na aplicação com base em *Web Element Locator Strategies*.
  - 1 spec comparativo em **Cypress** cobrindo o fluxo crítico principal (documentando trade-offs Playwright vs. Cypress).
  - Feature files em **BDD/Gherkin** + coleção **Postman + Newman** rodando no CI contra contratos da API.
  - Template formal de Bug Report reproduzível em `.github/ISSUE_TEMPLATE/bug_report.md` e `docs/TEST_PLAN.md` atualizado.
- **Critério de pronto:** `git tag v0.3.0` com Playwright, Cypress e Newman verdes no CI.

---

## `v0.4` — Integração Real com `pulsehook-api`, Tempo Real & Acessibilidade *(Cursos: Full Stack Open + freeCodeCamp Front/Back/QA)*

**Objetivo:** Conectar o dashboard ao backend real em produção e validar acessibilidade automatizada.
- **O que adicionar sobre a `v0.3`:**
  - Integração real com a API do **Projeto 01** (`pulsehook-api`) via BFF tipado (Node.js/Fastify ou Next API Routes) com cookies `HttpOnly`, CSRF e CORS restrito.
  - Estado remoto com **TanStack Query**, formulários validados com **Zod + React Hook Form** e atualizações em tempo real via **SSE/WebSockets**.
  - Auditoria automatizada de acessibilidade (**`axe-core`** integrado ao Playwright) garantindo zero violações críticas/sérias.
  - Deploy contínuo na **Vercel** apontando para ambiente de demonstração.
- **Critério de pronto:** `git tag v0.4.0`, deploy ao vivo na Vercel respondendo e `axe-core` verde no CI.

---

## `v1.0` — Testes de Carga (`k6`), Observabilidade Web & Entrega v1 *(Cursos: TAU Performance/Load + Mobile Testing)*

> **Marco importante:** Fecha integralmente a **v1 (nível Estágio/Júnior)** do [`02-dashboard-ts-qa-e2e.md`](02-dashboard-ts-qa-e2e.md).

**Objetivo:** Garantir resiliência sob carga, rastreamento de erros no cliente e validação em viewports móveis.
- **O que adicionar sobre a `v0.4`:**
  - Scripts de teste de carga com **`k6`** validando latência **p95** e taxa de erro no CI.
  - Integração do **Sentry** no frontend/BFF para captura de exceções com source maps.
  - Cenários Playwright em emulação mobile/responsiva validando layout e fluxos touch.
  - GIF curto de 15s + badges verdes de CI + link ao vivo no topo do `README.md`.
- **Critério de pronto:** `git tag v1.0.0`, relatório `k6` salvo em `docs/load-test.md` e pipeline 100% verde.
- **Post LinkedIn #3:** Release `v1.0.0` completa com GIF do dashboard ao vivo, métricas de E2E + `axe-core` + `k6` p95.

---

## `v2.0` — Upgrade Nível Pleno: Feature Flags, Contract Gate & AppSec Web *(Evolução Pleno)*

> **Marco final do repo:** Fecha a **Evolução v2 (Pleno)** sem criar outro projeto.

**Objetivo:** Provar maturidade em entrega progressiva segura, contratos tipados e segurança de aplicações web.
- **O que adicionar sobre a `v1.0`:**
  - **Feature Flags:** toggle funcional para novos widgets/fluxos sem redeploy, com suíte Playwright testando explicitamente ambos os estados (flag ON e flag OFF).
  - **Contract Gate no PR:** validação automática cruzando schema OpenAPI/Zod compartilhado entre `pulsehook-api` e frontend, bloqueando merge em quebra de contrato.
  - **AppSec Web:** **Security Headers** estritos no Next.js (`CSP` com nonce/restrita, `HSTS`, `X-Frame-Options`, `Referrer-Policy`) + testes automatizados no Playwright validando proteção contra XSS/CSRF e vazamento de sessão.
- **Critério de pronto:** `git tag v2.0.0` com Contract Gate e testes AppSec verdes no CI.
- **Post LinkedIn #4:** *"Como blindei um dashboard Next.js + Playwright para nível produção (Feature Flags, Contract Gate e Security Headers)"*.
