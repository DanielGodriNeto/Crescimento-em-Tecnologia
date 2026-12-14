# Roteiro 30s · LinkedIn + Animação — TAU Introduction to Playwright & Projeto 02 (`v0.1.0`)

> **Formato:** Vídeo vertical/quadrado animado de **30 segundos** (feito no Claude/React/Remotion ou animação HTML) + carrossel ou post curto acompanhando o vídeo.  
> **Regra de ouro:** 1 certificado = 1 post + 1 entrega prática real (sem prints vazios).

---

## 1. Storyboard Segundo a Segundo (30s)

### Cena 1 (`00s–05s`) — Gancho (O Problema)
- **Visual na tela:** Terminal escuro estilo Big Tech Release (`#0B0E14`) mostrando um teste E2E frágil com `sleep(3000)` e seletor CSS quebrando (`FAIL: Timeout 5000ms`), que rapidamente desliza e dá lugar ao badge **Playwright** (`PASS · 8/8`).
- **Texto grande na tela (máx. 6 palavras):** *"Ainda usa sleep() em testes E2E?"*
- **Narração / Legenda:** *"Testes frágeis quebram a cada deploy. Acabei de concluir Introduction to Playwright na TAU e já transformei em suíte real."*

### Cena 2 (`05s–13s`) — O Padrão que Resolve (POM + Locators + Auto-Wait)
- **Visual na tela:** Split animado limpo:
  - Esquerda: `DashboardPage.ts` com `getByRole()`, `getByLabel()`, `getByTestId()` destacando em verde (`#2EAD33`).
  - Direita: Pipeline **Auto-Waiting** acendendo em sequência: `Attached` → `Visible` → `Stable` → `Enabled` → `Click`.
- **Texto na tela:** *"TypeScript Strict + Page Object Model + Auto-Waiting nativo"*
- **Narração / Legenda:** *"Substituí seletores frágeis por Page Object Model tipado em TypeScript strict e web-first assertions sem nenhum wait fixo."*

### Cena 3 (`13s–22s`) — Prova Real Medida (Lab + Benchmark)
- **Visual na tela:** Cards estilo **Release Notes** exibindo o painel **PulseHook Delivery Monitor** (Projeto 02 `v0.1.0`) + Trace Viewer timeline + gráfico comparativo de barras:
  - `1 worker (4.0s)` vs `4 workers (2.1s)` — **1.90x speedup**.
  - `8/8 E2E specs passing · 0 tsc strict errors · Trace on-first-retry`.
- **Texto na tela:** *"8/8 specs E2E passando · Trace Viewer em falhas · Paralelismo real"*
- **Narração / Legenda:** *"Apliquei tudo num dashboard sandbox do Projeto 02 com TypeScript estrito, snapshots ARIA, Trace Viewer e benchmark de workers."*

### Cena 4 (`22s–30s`) — Fechamento & CTA
- **Visual na tela:** Certificado oficial TAU (`ID: cdc03542`, Renata Andrade) ao lado da interface `mapa-interativo.html` (Simulador de Locators & Quiz Cronometrado) + URL do repositório no GitHub.
- **Texto na tela:** *"Notas + Lab Playwright + Simulador no GitHub 👇"*
- **Narração / Legenda:** *"Todo o código, notas Obsidian e simulador interativo estão abertos no meu GitHub. Link nos comentários!"*

---

## 2. Prompt Pronto para Gerar a Animação no Claude

```text
Crie uma animação em HTML/CSS/JS (ou React/Remotion 1080x1080, 30fps, exatos 30 segundos = 900 frames) no estilo Big Tech Release Notes (fundo #0B0E14, cards #121721, bordas #212836, verde Playwright #2EAD33, ciano Trace #38BDF8, tipografia Space Grotesk + JetBrains Mono).

Cenas exatas:
- 0-5s: Código frágil com sleep(3000) + XPath falha em vermelho e é substituído por badge PASS 8/8. Texto: "Ainda usa sleep() em testes E2E?"
- 5-13s: Card "DashboardPage.ts (TS Strict)" com getByRole/getByLabel/getByTestId + pipeline Auto-Wait acendendo 5 nós (Attached -> Visible -> Stable -> Enabled -> Action).
- 13-22s: Release Card "PulseHook QA Lab v0.1.0" mostrando barra de progresso 8/8 PASS, Trace Viewer timeline e gráfico comparando 1 worker vs 4 workers com os valores do lab/BENCHMARK-RESULTS.md.
- 22-30s: Certificado TAU (ID cdc03542) + UI do Locator Simulator + CTA "Código, Notas & Lab no GitHub (DanielGodriNeto)".
```

---

## 3. Copy Pronta para o Post no LinkedIn

Acabei de concluir o curso **Introduction to Playwright** na Test Automation University (com a excelente [Renata Andrade](https://www.linkedin.com/in/renata-andrade/) / TAU) — e em vez de deixar só o certificado guardado, transformei o aprendizado em código executável para destravar a `v0.1.0` do meu **Projeto 02 (Dashboard TS Strict + QA E2E)**.

O que implementei na prática neste repositório:
- **TypeScript Strict (`strict: true`, 0 erros)** + **Page Object Model (`DashboardPage.ts`)** usando locators resilientes (`getByRole`, `getByLabel`, `getByTestId`).
- **Auto-Waiting & Web-First Assertions** sobre carregamento assíncrono real (zero `waitForTimeout`) + `toMatchAriaSnapshot`.
- **Benchmark real de paralelismo** (`1 worker` vs `4 workers`) + configuração pronta para CI (`forbidOnly`, `trace: 'on-first-retry'`).
- **App interativo (Big Tech Release UI):** grafo do curso, **Simulador de Locators & Auto-Wait** no navegador e **26 questões oficiais** em prova cronometrada.

O repositório completo com notas Obsidian, laboratório Playwright executável e simulador está no primeiro comentário 👇

#Playwright #QualityAssurance #TypeScript #TestAutomation #SoftwareEngineering
