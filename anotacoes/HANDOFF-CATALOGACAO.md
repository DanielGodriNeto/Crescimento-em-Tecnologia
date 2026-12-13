# Handoff — Catalogação de Certificações & Badges (Próximo Chat)

## 1. Contexto & Estado Atual (`HackerRank-SQL-Basic` Concluído)
A catalogação completa do **`HackerRank-SQL-Basic`** (`ID: FD42FBE736E7`) foi concluída e sincronizada em **Modo B (Só Prova / Zero Leak)**:
- **Repositório público:** https://github.com/DanielGodriNeto/HackerRank-SQL-Basic (`codegraph` inicializado, `17/17` testes `pytest`, benchmark `60,000` linhas até `76.8x`, playground `sql.js` WASM + Juiz Automático).
- **Mural do perfil (`DanielGodriNeto/README.md`):** seção `## Certifications & Badges` criada com o badge verificável do `HackerRank SQL (Basic)` — pronta para receber os badges retroativos abaixo.

---

## 2. Decisões Aprovadas (Obrigatórias)
1. **Zero Leak estrito:** nunca reproduzir, vazar ou parafrasear questões reais da prova do HackerRank. Todo material deve ser **100% autoral** baseado apenas no *syllabus* público oficial (`SELECT/WHERE/ORDER BY`, `JOINs`, `GROUP BY/HAVING`, `Subqueries/CTEs`, `Agregações & NULLs`, `Padrões de Entrevista`).
2. **Certificado & Badges (Seção 6 do playbook):**
   - `assets/`: PDF original + PNG 200 DPI + `assets/badge.svg` customizado.
   - Badge Shields.io clicável no `README.md` apontando para `https://www.hackerrank.com/certificates/fd42fbe736e7`.
   - Atualizar/criar seção **"Certificações & Badges"** no README do perfil (`~/Documents/Github/DanielGodriNeto/README.md`).
3. **Lab Prático + Suíte de Testes (`lab/`):**
   - Banco SQLite realista autoral (schema + seed) + **10–15 desafios inéditos**.
   - **Suíte executável (`lab/test_queries.py`)** validando todas as queries e edge cases (`NULL`, empates, agregações vazias).
   - **Benchmark real de performance:** script populando **50.000+ linhas** no SQLite e medindo tempo real + `EXPLAIN QUERY PLAN` (*Full Table Scan* vs. *Index Scan*), publicando os números medidos no `README.md`.
4. **Ciclo real no navegador (`mapa-interativo.html`, estilo Blueprint Mono):**
   - Grafo SVG clicável + progresso em `localStorage`.
   - **SQL Playground real via WebAssembly (`sql.js`):** executa SQL de verdade no browser contra o dataset do projeto + **juiz automático** dos desafios.
   - Quiz conceitual 100% autoral com **Prova Cronometrada** e filtro *"Só o que errei"*.
5. **Notas Obsidian-ready (`notas/`) & Extras:**
   - Módulos `01` a `06` com diagramas **Mermaid**, `[[wikilinks]]` e pegadinhas; `00-MAPA-HackerRank-SQL-Basic.md`, `CHEATSHEET-SQL-Basic.md`, `anki-sql-basic.csv` e `Entrevista-Ingles-e-Projetos.md` (conectando com `pulsehook-api` v0.3.0).
6. **Micro-commits atômicos & Zero atribuição de IA:**
   - Seguir estritamente a granularidade das Seções 3 e 5 de [CATALOGAR-CURSOS.md](../CATALOGAR-CURSOS.md) (3 commits por módulo, 1 por arquivo em `lab/`, 1 por feature no `mapa-interativo.html`, 1 por artefato de síntese) + `git push`.
7. **Sincronização pós-curso (Seção 4 do playbook):**
   - Copiar PDF para `~/Documents/Certificate/Certificados/HackerRank/`.
   - Criar nota em `~/Documents/Github/mapa-sistema/projetos/HackerRank-SQL-Basic.md` e rodar `python -I scripts/mapa_sync.py --public ../mapa-sistema-public` (commit + push em ambos).
   - Atualizar `~/Documents/Github/Resume-Portifolio-Vagas/` (`index.html` e `README.md`) com métricas medidas.
   - Rodar `codegraph init` em `~/Documents/Github/HackerRank-SQL-Basic`.

---

## 3. TODO Pendente (Não Esquecer)
- **Mural de Badges retroativo (`~/Documents/Github/DanielGodriNeto/README.md`):** criar badges Shields.io clicáveis + `assets/badge.svg` para **todos os cursos já concluídos** (AWS Cloud Practitioner Essentials, AI Fluency: Framework & Foundations, HackerRank REST API Intermediate `3d53ee0041dd`, etc.) — registrado também em [projeto-graph/INDEX.md](../projeto-graph/INDEX.md).
- **Fila seguinte em `~/Downloads/inbox-cursos/`:**
  1. `HackerRank-REST-API-Intermediate` (`3d53ee0041dd`) — Modo B
  2. `TAU-Advanced-Playwright` (`5b3ae3ab`) — Modo A
  3. `TAU-Introduction-to-Playwright` (`cdc03542`) — Modo A
  4. `Databricks-GenAI-Fundamentals` (`d4adbb5c-42c1-496a-992a-0aa36e491db3`) — Modo B

---

## 4. Como começar o próximo chat (copiar e colar)

```text
Leia `C:\Users\Mancato\Documents\Github\Crescimento-em-Tecnologia\CATALOGAR-CURSOS.md`, `projeto-graph/INDEX.md` e `anotacoes/HANDOFF-CATALOGACAO.md`. Execute a criação e catalogação completa do `HackerRank-SQL-Basic` no Modo B (Zero Leak + sql.js WASM + benchmark 50k+ + test_queries.py + badges + micro-commits atômicos + sincronização pós-curso). Depois me avise quando estiver pronto para tratarmos o TODO dos badges retroativos.
```
