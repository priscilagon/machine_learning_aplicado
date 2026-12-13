# Histórico de mudanças

Formato inspirado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/).

## [2.0.0] · 30/11/2026

### Reorganização (novo repositório)
- Estrutura consolidada em **uma pasta por tipo de material**.
<!-- PROFESSOR:INICIO -->
- `gabarito_oficial/` **espelha** as pastas dos enunciados; os gabaritos do projeto IBGE passam a ficar em `gabarito_oficial/atividades_avaliativas/ibge/`.
<!-- PROFESSOR:FIM -->
- Documentação separada em `docs/guias/` (como), `docs/anotacoes/` (o quê) e `docs/professor/`.
- Projeto IBGE integrado: notebooks em `notebooks/ibge/`, atividades em `atividades_avaliativas/ibge/`, projeto em `projetos_referencia/ibge/`.
- Cópias repetidas removidas (notebook Iris em 4 lugares, ciclo 1–6 em 2, versões executadas das atividades IBGE).
- README personalizado, `CONTRIBUTING.md`, `CITATION.cff` e `CODEOWNERS`.

### Adicionado
- Ciclo de ML 1 a 6 com **Iris**: versão do estudante com exercícios "SUA VEZ".
<!-- PROFESSOR:INICIO -->
- **Gabarito final em Python** do ciclo 1 a 6 (notebook e `.py`) e **gabarito oficial das 20 questões** do notebook Iris (`.docx`).
<!-- PROFESSOR:FIM -->
- Atividade prática em **duplas** (Iris).
- Testes: ausência de arquivos duplicados, botões do Colab dentro dos notebooks e versão do estudante sem vazamento.

<!-- PROFESSOR:INICIO -->
Migração arquivo a arquivo: [`docs/professor/migracao-do-repositorio-antigo.md`](docs/professor/migracao-do-repositorio-antigo.md).
<!-- PROFESSOR:FIM -->

## [1.0.0] · novembro/2026
- Repositório inicial `machine_learning_cetam_60h`: código das aulas, notebooks, atividades, avaliações, avaliação prática, projeto integrador e gabarito.
