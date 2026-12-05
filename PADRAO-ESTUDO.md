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
