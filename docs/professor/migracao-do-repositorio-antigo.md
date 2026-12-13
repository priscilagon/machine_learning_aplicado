# Migração do repositório antigo (`machine_learning_cetam_60h`)

Este documento explica **para onde foi cada coisa** quando o repositório antigo foi reorganizado neste. O mapa completo, arquivo a arquivo, está em [`migracao-mapa.csv`](migracao-mapa.csv).

## O que mudou, em uma tabela

| Antes | Agora |
|---|---|
| `gabarito/` | [`gabarito_oficial/`](../../gabarito_oficial/README.md), espelhando as pastas dos enunciados |
| `gabarito/material/` | `gabarito_oficial/documentos/` |
| `gabarito/*.csv` | `gabarito_oficial/avaliacoes/` (e `notebook_iris_pontuacao.csv` em `gabarito_oficial/atividades_avaliativas/notebook_iris/`) |
| `docs/cronograma.md` | `docs/anotacoes/cronograma.md` |
| `docs/fluxo-git.md`, `docs/estrutura-do-repositorio.md` | `docs/guias/` |
| `ml-ibge-cetam/docs/conceitos/aula_NN.md` | `docs/anotacoes/aula_NN.md` |
| `ml-ibge-cetam/docs/como-usar.md` | `docs/guias/guia-do-estudante.md` (reescrito) |
| `ml-ibge-cetam/notebooks/00_guia_completo/` e `ML_Aplicado_IBGE_Completo_…ipynb` | `notebooks/ibge/` |
| `ml-ibge-cetam/notebooks/01_…` e `02_…` | `atividades_avaliativas/ibge/` |
| `ml-ibge-cetam/professor/gabaritos/` | `gabarito_oficial/atividades_avaliativas/ibge/` |
| `ml-ibge-cetam/projeto-integrador/` | `projetos_referencia/ibge/` |
| `ml-ibge-cetam/data/raw/conjunto-dados.csv` | `data/ibge/conjunto-dados.csv` |
| `ml-ibge-cetam/projeto_ibge/consultaIBGE.py` | `src/ibge/consultaIBGE.py` |
| `entrega_projeto_iris/` | `projetos_referencia/iris_entrega/` |
| `notebooks/ciclo_1_a_6/` | `notebooks/ciclo_1_a_6/provedor/` (e novo `iris/`) |

## O que foi removido (e por quê)

| Antes | Onde está agora | Motivo |
|---|---|---|
| `ML_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb` | `notebooks/iris/…` | Cópia da raiz era a versão salva no Colab (com botão Abrir no Colab): é a que foi mantida, em `notebooks/iris/`. |
| `ml-iris-cetam/` | `vários` | Cópias idênticas ou variantes do notebook Iris e do `iris.csv`; os `.docx` repetem o conteúdo dos cadernos de `avaliacoes/` e `gabarito_oficial/documentos/` (os `.pdf` foram mantidos). |
| `ciclo_ml/` | `notebooks/ciclo_1_a_6/provedor/` | Cópia idêntica de `notebooks/ciclo_1_a_6/`; a pasta `saida/` era resultado de execução. |
| `ml-ibge-cetam/notebooks/03_atvidade_dividida/` | `atividades_avaliativas/ibge/` | Mesmas atividades dos itens 01 e 02, só que já executadas no Colab (com saídas) e com nome de pasta digitado errado. |
| `ml-ibge-cetam/{README.md,.gitignore,requirements.txt,tests/}` | `README.md, .gitignore, requirements.txt, tests/` | Substituídos pelos arquivos da raiz; o conteúdo útil do README virou `notebooks/ibge/README.md` e `projetos_referencia/ibge/README.md`. |
| `ml-ibge-cetam/professor/README.md` | `gabarito_oficial/README.md` | Fundido ao índice do gabarito oficial. |
| `ml-ibge-cetam/docs/conceitos/README.md` | `docs/anotacoes/README.md` | Reescrito (mesma tabela das 20 aulas, com instruções de uso). |
| `.gitignore, README.md (raiz), notebooks/README.md` | `novos` | Reescritos para a nova estrutura. |

Arquivos do repositório antigo **não copiados**: 25 (cópias repetidas, saídas de execução e arquivos substituídos). Lista:

- `.gitignore`
- `ciclo_ml/README.md`
- `ciclo_ml/ciclo_ml_1_a_6.ipynb`
- `ciclo_ml/ciclo_ml_1_a_6.py`
- `ciclo_ml/clientes_internet_ficticio.csv`
- `ciclo_ml/requirements.txt`
- `ciclo_ml/saida/01_exploracao.png`
- `ciclo_ml/saida/02_avaliacao.png`
- `ciclo_ml/saida/03_importancia.png`
- `ciclo_ml/saida/diario_de_transformacoes.csv`
- `ciclo_ml/saida/dicionario_de_dados.csv`
- `ciclo_ml/saida/modelo_final.joblib`
- `ciclo_ml/saida/resumo_para_gestor.md`
- `ciclo_ml/saida/tabela_de_experimentos.csv`
- `ml-ibge-cetam/.gitignore`
- `ml-ibge-cetam/README.md`
- `ml-ibge-cetam/notebooks/03_atvidade_dividida/MACHINE_LEARNING_ibge_PARTE2_ALUNO.ipynb`
- `ml-ibge-cetam/notebooks/03_atvidade_dividida/MACHINE_LEARNINGl_ibge_PARTE1_ALUNO.ipynb`
- `ml-ibge-cetam/professor/README.md`
- `ml-ibge-cetam/requirements.txt`
- `ml-ibge-cetam/tests/validar_notebooks.py`
- `ml-iris-cetam/MACHINE_LEARNING_Aplicado_Iris_Completo_Aulas_1_a_20.ipynb`
- `ml-iris-cetam/ML_Aplicado_Iris_20_Questoes_Caderno_do_Estudante.docx`
- `ml-iris-cetam/ML_Aplicado_Iris_Guia_do_Professor_Procedimentos_e_Gabarito.docx`
- `ml-iris-cetam/iris.csv`

## O que foi adicionado

- Ciclo de ML 1 a 6 com **Iris**, versão do estudante e **gabarito final em Python**.
- Gabarito oficial das 20 questões do notebook Iris (`.docx`).
- Atividade prática em duplas (Iris), versões do estudante e da professora.
- README personalizado, `CONTRIBUTING.md`, `CHANGELOG.md`, `CITATION.cff`, `CODEOWNERS`, guias e índices.

## Botões "Abrir no Colab"

Os botões dentro dos notebooks e dos `.md` foram reescritos para os novos caminhos (`priscilagon/machine_learning_aplicado`). Se publicar com outro nome, rode `python scripts/definir_repositorio.py DONO/REPOSITORIO` e ajuste os botões dentro dos notebooks (o teste `pytest` avisa).
