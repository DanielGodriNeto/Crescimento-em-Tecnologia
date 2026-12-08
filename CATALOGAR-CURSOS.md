# Playbook — Catalogar Cursos no Padrão 110%

> **Pré-requisito obrigatório:** Leia primeiro [PADRAO-ESTUDO.md](PADRAO-ESTUDO.md) antes de iniciar qualquer curso.  
> **Uso:** Sempre que você concluir um curso, salvar os HTMLs das páginas (com *Transcript* aberto) em `~/Downloads/inbox-cursos/` e guardar o certificado/badge em `~/Downloads/`, basta pedir para **catalogar o curso**.

---

## 1. Entradas Esperadas
- **Capturas HTML:** `~/Downloads/inbox-cursos/YYYYMMDD-*.html` (salvas via extensão/atalho com abas de *Transcript* e quiz abertas).
- **Certificado / Badge:** PDF em `~/Downloads/` (será copiado para `~/Documents/Certificate/Certificados/<Provedor>/` e para `assets/` do repositório).

---

## 2. Estrutura do Repositório Dedicado (`~/Documents/Github/<Nome-do-Curso>/`)
Criar repositório público no GitHub (`gh repo create <Nome-do-Curso> --public --source=. --remote=origin`) com:

1. **`.gitignore`** — ignorar `.codegraph/`, arquivos temporários e nunca subir HTMLs brutos de `inbox-cursos/`.
2. **`assets/`** — PDF original do certificado/badge + PNG em alta resolução (200 DPI via PyMuPDF) para o `README.md`.
3. **`videos.json`** — catálogo estruturado (`order`, `slug`, `title`, `module`, `duration_min`, `youtube_url`, `note_path`).
4. **`notas/` (Obsidian-Ready):**
   - `01-<Aula>.md` ... `NN-<Aula>.md` com: resumo fiel à transcrição, diagrama **Mermaid** da aula, conexões `[[wikilinks]]`, link direto do vídeo no YouTube e 2–3 questões simuladas comentadas.
   - `NN+1-Course-Quiz-Oficial.md`: todas as questões oficiais capturadas com alternativas, gabarito e justificativa.
   - `00-MAPA-<Curso>.md`: MOC central ligando todas as notas, cheatsheet, Anki, `videos.json` e `mapa-interativo.html`.
   - `CHEATSHEET-<Curso>.md`: guia de 1 página para revisão rápida.
   - `anki-<curso>.csv`: deck de flashcards (`Front,Back,Tags`) pronto para Anki / Learn Harness.
5. **`mapa-interativo.html` (Estilo Blueprint Mono):**
   - Fundo `#0d1117`, cards `#161b22`, bordas `#30363d`, tipografia monospace (`Cascadia Code`/`Consolas`), destaque âmbar `#f59e0b` e ciano `#38bdf8`.
   - Aba 1: Grafo SVG clicável + links de vídeo + progresso `localStorage`.
   - Aba 2: Laboratório prático / ferramenta interativa 110% do domínio do curso.
   - Aba 3: Quiz oficial + simulado com **Prova Cronometrada** e filtro *"Só o que errei"*.
6. **`README.md` Showcase:** badge PNG, links para PDF, app interativo, extras 110% e tabela completa de aulas/vídeos/notas.

---

## 3. Regra Estrita de Micro-Commits Atômicos (Revertibilidade Por Feature)
**Proibido juntar uma aula inteira ou o app inteiro em um único commit.** Cada unidade abaixo deve ser **1 commit separado** (para que qualquer camada ou feature possa ser revertida isoladamente com `git revert`):

### Por aula (`01` a `NN`) — 3 commits separados:
1. `docs(lesson-XX): add concept summary and transcript notes` (frontmatter + objetivos + resumo fiel à transcrição)
2. `docs(lesson-XX): add Mermaid diagram and Obsidian connections` (diagrama Mermaid específico da aula + `[[wikilinks]]`)
3. `test(lesson-XX): add simulated questions and YouTube reference` (link direto do vídeo + questões simuladas comentadas)

### Por artefato de síntese — 1 commit por arquivo:
- `chore: add .gitignore for local .codegraph index`
- `docs(assets): add completion badge (PDF and PNG)`
- `feat(videos): add structured YouTube video catalog`
- `test(quiz): add official Course Quiz questions with rationales`
- `docs(moc): add global Obsidian MOC`
- `docs(cheatsheet): add 1-page cheatsheet`
- `docs(anki): add Anki CSV flashcard deck`
- `docs(readme): add course showcase README`

### No `mapa-interativo.html` — 4 commits separados por feature:
1. `feat(app): add Blueprint Mono shell, tabs and lesson SVG graph`
2. `feat(app): add YouTube links and localStorage progress tracking to graph`
3. `feat(app): add interactive domain lab / builder (110%)`
4. `feat(app): add quiz, timed exam mode and wrong-only filter`

- Fazer `git push` após cada commit (ou ao fim de cada batch autorizado).
- Zero atribuição de IA em mensagens de commit, código ou notas.

---

## 4. Sincronização Obrigatória Pós-Curso
1. **Certificados locais:** copiar o PDF com nome claro para `~/Documents/Certificate/Certificados/<Provedor>/`.
2. **Obsidian Central (`~/Documents/Github/mapa-sistema/`):** criar `projetos/<Nome-do-Curso>.md` (`categoria`, `estado`, `## Resumo`, `## Relacionados`), rodar `python -I scripts/mapa_sync.py --public ../mapa-sistema-public`, commitar e dar push (em `mapa-sistema` e `mapa-sistema-public`).
3. **Portfólio (`~/Documents/Github/Resume-Portifolio-Vagas/`):** atualizar `index.html` (PT/EN/JP) e `README.md` com métricas reais medidas e dar push.
4. **CodeGraph:** rodar `codegraph init` no repositório novo do curso.
