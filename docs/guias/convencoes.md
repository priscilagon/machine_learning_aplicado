# Convenções do repositório

Regras simples que mantêm o repositório previsível. Quem for contribuir, leia também o [`CONTRIBUTING.md`](../../CONTRIBUTING.md).

## 1. Princípios de organização

1. **Uma pasta por tipo de material:** código em `src/`, notebooks em `notebooks/`, enunciados em `atividades_avaliativas/` e `avaliacoes/`, prova prática em `avaliacao_pratica/`, modelo de equipe em `projeto_integrador/`.
<!-- PROFESSOR:INICIO -->
2. **Gabarito espelhado:** o gabarito de qualquer item fica no **mesmo caminho relativo** dentro de `gabarito_oficial/`. Quem encontra o enunciado encontra a resposta sem procurar.
<!-- PROFESSOR:FIM -->
3. **Nada duplicado:** cada arquivo existe uma única vez. Um teste automático (`tests/test_estrutura.py`) falha se dois arquivos grandes forem idênticos.
<!-- PROFESSOR:INICIO -->
4. **Versão do estudante gerada, não escrita:** `python scripts/exportar.py aluno` remove `gabarito_oficial/`, `slides/` e `docs/professor/` e os trechos marcados com `PROFESSOR:INICIO/FIM`. Edite só o repositório completo.
<!-- PROFESSOR:FIM -->
5. **Dados ao lado de quem usa:** bases pequenas ficam junto do notebook (`notebooks/iris/iris.csv`); bases de apoio compartilhadas ficam em `data/`. Dados pessoais **nunca** entram.

## 2. Nomes

| Item | Padrão | Exemplo |
|---|---|---|
| Pastas | minúsculas, sem acento, `_` entre palavras | `atividades_avaliativas` |
| Código das aulas | `aulaNN_assunto.py` | `aula07_modelos_supervisionados_ii.py` |
| Anotações | `aula_NN.md` | `aula_07.md` |
| Atividades | `aulaNN_assunto.md` e `questaoNN_assunto.md` | `aula04_limpeza_de_dados.md` |
| Notebooks completos | `ML_Aplicado_<Caso>_Completo_Aulas_1_a_20.ipynb` | `ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb` |
| Versões de um notebook | sufixo `_ALUNO` e `_GABARITO` | `ciclo_ml_1_a_6_iris_ALUNO.ipynb` |
| Cadernos | `..._Aluno.docx` / `..._Professor.docx` | `Avaliacoes_Machine_Learning_Aplicado_Aluno.docx` |
| Branches | `area/assunto` | `modelo/random-forest` |
| Commits | verbo no presente, em português | `Corrige vazamento: ajusta o escalonador só no treino` |

## 3. Notebooks

- Células numeradas `A.B` (aula e posição) nos notebooks completos; tabelas com **linhas e colunas numeradas**, alinhadas e com vírgula decimal (função `mostrar()`).
- `SEED = 42` no início; nenhum caminho absoluto; dados embutidos ou lidos da própria pasta.
- Notebooks **completos** são versionados **executados** (as saídas aparecem no GitHub). Versões **do estudante** com exercícios (`_ALUNO`) vão **sem saídas**.
- Nenhuma saída de erro salva (um teste confere).
- Botões *Abrir no Colab* apontam para caminhos que existem; para trocar de repositório use `python scripts/definir_repositorio.py DONO/REPOSITORIO`.

## 4. Documentos

- Markdown para tudo o que o estudante lê no GitHub; `.docx` (e `.pdf`) para cadernos que serão impressos ou entregues.
- Números com vírgula decimal e unidades escritas; termos em inglês em *itálico* na primeira vez (ex.: *overfitting*).
- Links **relativos**; `python scripts/verificar_links.py` confere todos.

## 5. O que não vai para o Git

Ambientes virtuais, `__pycache__`, `.ipynb_checkpoints`, dados brutos de projetos de equipe (`projeto_integrador/data/raw/*`), segredos (`.env`, chaves) e pastas de saída geradas ao executar notebooks (`saida*/`). Veja o [`.gitignore`](../../.gitignore).

## 6. Manutenção

```bash
python scripts/gerar_arvore.py      # atualiza docs/guias/estrutura-do-repositorio.md
python scripts/verificar_links.py   # confere links relativos nos .md
pytest -q                           # tudo acima, mais notebooks, bases e gabarito
```
