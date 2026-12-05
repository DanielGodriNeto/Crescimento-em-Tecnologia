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
   - **Grafo visual clicável** com todos os módulos/lições (ao clicar no nó, exibe resumo, pontos-chave e conexões).
   - **Exemplo / Simulador interativo** aplicando os conceitos do módulo na prática.
   - **Simulado interativo** com placar, feedback imediato e explicação de cada questão.
4. **Agregação Contínua no Mapa Global do Curso:**
   - Atualizar `00-MAPA-<CURSO>.md` (MOC + Mermaid global).
   - Atualizar `mapa-interativo.html` agregando os novos nós, simuladores e questões.
   - Atualizar o status e feedback em `cursos/CURSOS-GRATUITOS.md`.
5. **GitHub Atualizado por Marco:**
   - Micro-commit semântico + `git push` automático no repositório público `Crescimento-em-Tecnologia`.
   - Nunca subir `anotacoes/inbox/` (HTMLs brutos ficam locais no `.gitignore`).

## Regra dos 110% (Extrapolar o Pedido)
Entregar tudo acima é **100%** (o básico combinado). Para entregar **110%** em todo módulo/curso, sempre agregar valor extra não pedido que acelere sua aprovação em vagas e provas:
- **Deck Anki + Learn Harness (`estudos-hub/srs_cards.json`):** gerar flashcards de repetição espaçada prontos para o Anki e injetar os cards MCQ direto no `estudos-hub/srs_cards.json` (Learn Harness).
- **Ponte direta para Entrevista em Inglês (`#117`):** 2–3 perguntas reais de entrevista técnica em inglês sobre o módulo com resposta modelo curta.
- **Ponte direta para os 5 Projetos:** mostrar exatamente onde aplicar o conceito do módulo no Projeto 01–05 (código/arquitetura real, não só teoria).
- **Cheatsheet de 1 página + Revisão inteligente:** manter um resumo de véspera crescente e modo *"revisar só o que errei"* salvo no navegador (`localStorage`).
