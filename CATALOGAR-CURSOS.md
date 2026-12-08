# Playbook — Catalogar Cursos no Padrão 110%

> **Uso:** Sempre que você concluir um curso, salvar os HTMLs das páginas (com *Transcript* aberto) em `~/Downloads/inbox-cursos/` e guardar o certificado/badge em `~/Downloads/`, basta pedir para **catalogar o curso**. Este playbook garante execução idêntica ao padrão **AWS Cloud Practitioner Essentials** / **AI Fluency: Framework and Foundations**.

---

## 1. Entradas Esperadas
- **Capturas HTML:** `~/Downloads/inbox-cursos/YYYYMMDD-*.html` (salvas via extensão/atalho com abas de *Transcript* e quiz abertas).
- **Certificado / Badge:** PDF em `~/Downloads/` (será copiado para `~/Documents/Certificate/Certificados/<Provedor>/` e para `assets/` do repositório).

---

## 2. Estrutura do Repositório Dedicado (`~/Documents/Github/<Nome-do-Curso>/`)
Criar repositório público no GitHub (`gh repo create <Nome-do-Curso> --public --source=. --remote=origin`) com:

1. **`assets/`**
   - PDF original do certificado/badge.
   - PNG em alta resolução (200 DPI via PyMuPDF) para exibição direta no `README.md`.
2. **`videos.json`** (quando houver vídeos incorporados/YouTube)
   - Array estruturado com `order`, `slug`, `title`, `module`, `duration_min`, `youtube_url` e `note_path`.
3. **`notas/` (Obsidian-Ready)**
   - `01-<Aula>.md` ... `NN-<Aula>.md`: **1 nota atômica por aula/lição**, contendo:
     - Frontmatter YAML (`curso`, `modulo`, `aula`, `duracao_min`, `video`, `tags`).
     - Link direto do vídeo (quando houver).
     - Resumo fiel à transcrição e conceitos-chave.
     - Exercícios/pegadinhas e 2–3 questões simuladas com gabarito comentado.
     - Conexões `[[wikilinks]]` para o Graph View do Obsidian.
   - `NN+1-Course-Quiz-Oficial.md`: todas as questões oficiais capturadas com alternativas, resposta correta e justificativa.
   - `00-MAPA-<Curso>.md`: MOC central ligando todas as notas, cheatsheet, Anki, `videos.json` e `mapa-interativo.html`.
   - `CHEATSHEET-<Curso>.md`: guia de 1 página para revisão rápida.
   - `anki-<curso>.csv`: deck de flashcards (`Front,Back,Tags`) pronto para Anki / Learn Harness.
4. **`mapa-interativo.html` (Estilo Blueprint Mono)**
   - Fundo `#0d1117`, cards `#161b22`, bordas `#30363d`, tipografia monospace (`Cascadia Code`/`Consolas`), destaque âmbar `#f59e0b` e ciano `#38bdf8`.
   - **Aba 1 — Grafo Global:** SVG interativo com painel de detalhes, link para vídeos/notas e progresso salvo em `localStorage`.
   - **Aba 2 — Laboratório / Prática 110%:** ferramenta interativa específica para o domínio do curso (ex.: simulador de arquitetura, prompt builder, checklist auditável).
   - **Aba 3 — Quiz & Prova Cronometrada:** questões oficiais + simuladas com timer oficial, filtro *"Só o que errei"* e justificativas.
5. **`README.md` Showcase**
   - Imagem PNG da badge/certificado, links para PDF, app interativo, extras 110% e tabela completa de aulas/vídeos/notas.

---

## 3. Regras de Git & Qualidade
- **Micro-commits semânticos atômicos:** **1 unidade lógica = 1 commit** (`docs(assets)`, `feat(videos)`, 1 commit por nota `docs(notas)`, 1 para quiz, 1 para MOC, 1 para cheatsheet, 1 para Anki, `feat(app)`, `docs(readme)`).
- **`git push` após cada commit** (quando solicitado push contínuo) ou ao fim de cada batch.
- **Zero atribuição de IA** em mensagens de commit, código ou notas.
- **Nunca subir HTMLs brutos** de `inbox-cursos/` para o repositório.

---

## 4. Sincronização Obrigatória Pós-Curso
1. **Certificados locais:** copiar o PDF com nome claro para `~/Documents/Certificate/Certificados/<Provedor>/`.
2. **Obsidian Central (`~/Documents/Github/mapa-sistema/`):**
   - Criar nota em `projetos/<Nome-do-Curso>.md` preenchendo `categoria`, `estado`, `## Resumo` e `## Relacionados`.
   - Executar `python -I scripts/mapa_sync.py --public ../mapa-sistema-public`.
   - Commitar e fazer push no `mapa-sistema`.
3. **Portfólio (`~/Documents/Github/Resume-Portifolio-Vagas/`):**
   - Atualizar `index.html` (card de credenciais e timeline PT/EN/JP) e `README.md` com métricas reais medidas.
   - Commitar e fazer push.
4. **CodeGraph:** rodar `codegraph init` no repositório novo do curso.
