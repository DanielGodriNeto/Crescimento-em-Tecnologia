# Padrão Default de Estudo (110%) — Crescimento em Tecnologia

> **Regra permanente:** Este padrão vale como **default obrigatório** para **todos os cursos, módulos e páginas** processados neste repositório.

## O Que Entregar em Todo Módulo / Curso
1. **Notas Atômicas por Página/Lição (Obsidian-ready):**
   - Arquivo `.md` próprio por lição em `anotacoes/<curso>/`.
   - `[[wikilinks]]` conectando conceitos entre si (para o Graph View do Obsidian).
   - **Pontos importantes & pegadinhas de prova** destacados.
   - **Mapa Mermaid específico da página** quando houver fluxo/hierarquia.
2. **Questões Oficiais + Questões Simuladas Inéditas:**
   - Todas as questões oficiais capturadas com **resposta correta + justificativa**.
   - **Questões simuladas extras** criadas diretamente a partir do transcrito das aulas para fixação ativa.
3. **App HTML Interativo do Curso (`mapa-interativo.html`):**
   - **Estilo visual padrão (Blueprint Mono / AWS HUD):** fundo `#0d1117`, painéis `#161b22`, bordas `#30363d`, grade técnica no canvas, títulos monospace (`Cascadia Code`/`Consolas`), destaque âmbar `#f59e0b` e ciano `#38bdf8`.
   - **Grafo visual clicável** com todos os módulos/lições (ao clicar no nó, exibe resumo, pontos-chave e conexões).
   - **Exemplo / Simulador interativo** aplicando os conceitos do módulo na prática.
   - **Simulado interativo** com placar, feedback imediato e explicação de cada questão.
4. **Agregação Contínua no Mapa Global do Curso:**
   - Atualizar `00-MAPA-<CURSO>.md` (MOC + Mermaid global).
   - Atualizar `mapa-interativo.html` agregando os novos nós, simuladores e questões.
   - Atualizar o status e feedback em `cursos/CURSOS-GRATUITOS.md`.
5. **GitHub Atualizado por Marco (Micro-Commits Atômicos Obrigatórios — Todos os Cursos):**
   - **1 unidade lógica = 1 commit semântico** (nunca agrupar várias features ou seções no mesmo commit).
   - **Por lição/página (3 commits separados):**
     1. `docs(<curso>): add concept notes for <lição>` (resumo + tabela conceitual)
     2. `docs(<curso>): add Mermaid diagram and exam traps for <lição>`
     3. `docs(<curso>): add English interview Q&A and project bridge for <lição>`
   - **Por simulado (2 commits separados):**
     1. `test(<curso>): add official Assessment questions for <módulo>`
     2. `test(<curso>): add extra simulated questions from transcript for <módulo>`
   - **No `mapa-interativo.html` (1 commit por feature — nunca misturar):**
     1. `feat(<curso>): add <módulo> nodes to interactive SVG graph`
     2. `feat(<curso>): add <módulo> scenarios to interactive lab/advisor`
     3. `feat(<curso>): add <módulo> questions and filter to interactive quiz`
     4. `feat(<curso>): add <nova feature 110%> to interactive map` (1 commit por feature nova)
   - **Nos extras 110% (1 commit por artefato):** Cheatsheet, Anki CSV, Mapa Global (`00-MAPA-*.md`) e Tracker (`cursos/CURSOS-GRATUITOS.md`).
   - `git push` automático ao final de cada batch.
   - Nunca subir `anotacoes/inbox/` (HTMLs brutos ficam locais no `.gitignore`).

## Regra dos 110% (Extrapolar o Pedido)
Entregar tudo acima é **100%** (o básico combinado). Para entregar **110%** em todo módulo/curso, sempre agregar valor extra não pedido que acelere sua aprovação em vagas e provas:
- **Deck Anki + Learn Harness (`estudos-hub/srs_cards.json`):** gerar flashcards de repetição espaçada prontos para o Anki e injetar os cards MCQ direto no `estudos-hub/srs_cards.json` (Learn Harness).
- **Ponte direta para Entrevista em Inglês (`#117`):** 2–3 perguntas reais de entrevista técnica em inglês sobre o módulo com resposta modelo curta.
- **Ponte direta para os 5 Projetos:** mostrar exatamente onde aplicar o conceito do módulo no Projeto 01–05 (código/arquitetura real, não só teoria).
- **Cheatsheet de 1 página + Revisão inteligente:** manter um resumo de véspera crescente e modo *"revisar só o que errei"* salvo no navegador (`localStorage`).
